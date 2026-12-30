import base64
import datetime
import hashlib
import hmac
import json
import pathlib
import unittest

from costnative.webhooks import (
    WEBHOOK_TOLERANCE,
    WebhookVerificationError,
    verify_webhook,
)

# The Go SDK's vectors (testdata/webhook-vectors.json in costnative-go), copied here
# unchanged: the TypeScript client and the n8n trigger verify the same cases. A case's secret is its
# secretPrefix and secret joined, as the file never holds a whole whsec_ secret (its _comment says why).
VECTORS = json.loads((pathlib.Path(__file__).parent / "webhook-vectors.json").read_text(encoding="utf-8"))
for _case in VECTORS["cases"]:
    _case["secret"] = _case.pop("secretPrefix", "") + _case["secret"]
LIBRARY_FORM = "a secret in the library form, keyed by its decoded bytes"
# Joined from two halves for the reason the vectors' secrets are.
SECRET = "whsec_" + "AQIDBAUGBwgJCgsMDQ4PEBESExQVFhcYGRobHB0eHyA="


def at(seconds: int) -> datetime.datetime:
    return datetime.datetime.fromtimestamp(seconds, datetime.UTC)


SIGNED_AT = at(1795000000)


def signed(body: bytes) -> dict[str, str]:
    """The headers of a delivery of ``body``, signed with ``SECRET`` at ``SIGNED_AT``."""
    timestamp = str(int(SIGNED_AT.timestamp()))
    key = base64.b64decode(SECRET.removeprefix("whsec_"))
    signature = hmac.new(key, f"msg.{timestamp}.".encode() + body, hashlib.sha256).digest()
    return {
        "webhook-id": "msg",
        "webhook-timestamp": timestamp,
        "webhook-signature": "v1," + base64.b64encode(signature).decode(),
    }


class VerifyWebhookTests(unittest.TestCase):
    def test_shared_vectors_accept_or_refuse_each_as_stated(self) -> None:
        self.assertEqual(datetime.timedelta(seconds=VECTORS["toleranceSeconds"]), WEBHOOK_TOLERANCE)
        for case in VECTORS["cases"]:
            with self.subTest(case["name"]):
                body = case["body"].encode()
                now = at(case["now"])
                if case["valid"]:
                    self.assertIsInstance(verify_webhook(body, case["headers"], case["secret"], now=now), dict)
                else:
                    with self.assertRaises(WebhookVerificationError) as refused:
                        verify_webhook(body, case["headers"], case["secret"], now=now)
                    self.assertEqual(case["error"], refused.exception.code)

    def test_a_delivery_returns_its_envelope(self) -> None:
        case = next(c for c in VECTORS["cases"] if c["name"] == LIBRARY_FORM)
        event = verify_webhook(case["body"], case["headers"], case["secret"], now=at(case["now"]))
        self.assertEqual("budget_alert", event["type"])
        self.assertEqual(case["headers"]["webhook-id"], event["deliveryId"])
        self.assertEqual("bud_7Lm2Qx9Rt4Vw6Yz8Ab1Cd3", event["data"]["budgetId"])
        self.assertEqual("app_3hT8kQ2mN5pR7vX9zB1cD4", event["notificationChannelId"])

    def test_an_event_delivery_returns_its_event_id(self) -> None:
        body = b'{"type":"budget_alert","deliveryId":"delivery-1","eventId":"evt_fioMX0Gdg0um4nHE2LMPlQ","data":{}}'
        event = verify_webhook(body, signed(body), SECRET, now=SIGNED_AT)
        self.assertEqual("evt_fioMX0Gdg0um4nHE2LMPlQ", event["eventId"])

    def test_an_event_with_links_returns_them(self) -> None:
        body = (
            b'{"type":"budget_alert","isTest":true,"data":{},"links":{"console":"https://app.costnative.com/budgets/bud_1",'
            b'"api":"https://api.costnative.com/v1/budgets/bud_1"}}'
        )
        event = verify_webhook(body, signed(body), SECRET, now=SIGNED_AT)
        self.assertEqual(
            {
                "console": "https://app.costnative.com/budgets/bud_1",
                "api": "https://api.costnative.com/v1/budgets/bud_1",
            },
            event["links"],
        )
        self.assertIs(True, event["isTest"])

    def test_a_signed_body_that_is_no_event_is_refused(self) -> None:
        for body in (b"[]", b"not json"):
            with self.subTest(body):
                with self.assertRaises(WebhookVerificationError) as refused:
                    verify_webhook(body, signed(body), SECRET, now=SIGNED_AT)
                self.assertEqual("invalid_body", refused.exception.code)

    def test_a_header_no_sender_writes_is_refused_not_raised(self) -> None:
        sent = {"webhook-id": "msg", "webhook-timestamp": "1795000000", "webhook-signature": "v1,AAAA"}
        cases = {
            "seconds past the last year a datetime holds": (
                {"webhook-timestamp": "9" * 17},
                "timestamp_out_of_tolerance",
            ),
            "seconds before the first": ({"webhook-timestamp": "-" + "9" * 17}, "timestamp_out_of_tolerance"),
            "the last second of 64 bits": ({"webhook-timestamp": str(2**63 - 1)}, "timestamp_out_of_tolerance"),
            "seconds past 64 bits": ({"webhook-timestamp": str(2**63)}, "invalid_timestamp"),
            "more digits than int() reads": ({"webhook-timestamp": "9" * 5000}, "invalid_timestamp"),
            "a signature that is not ASCII": ({"webhook-signature": "v1,\u00e9"}, "signature_mismatch"),
            # A server that decodes headers with surrogateescape hands a byte that is not UTF-8 on like this.
            "an id with an undecodable byte": ({"webhook-id": "msg\udce9"}, "signature_mismatch"),
        }
        for case, (header, code) in cases.items():
            with self.subTest(case):
                with self.assertRaises(WebhookVerificationError) as refused:
                    verify_webhook(b"{}", {**sent, **header}, SECRET, now=at(1795000000))
                self.assertEqual(code, refused.exception.code)

    def test_the_clock_is_now_by_default(self) -> None:
        headers = {"webhook-id": "msg", "webhook-timestamp": "1", "webhook-signature": "v1,AAAA"}
        with self.assertRaises(WebhookVerificationError) as refused:
            verify_webhook(b"{}", headers, SECRET)
        self.assertEqual("timestamp_out_of_tolerance", refused.exception.code)

    def test_a_secret_of_another_form_is_refused_whatever_the_request_carries(self) -> None:
        for secret in ("", "whsec_", "free text", SECRET.removeprefix("whsec_"), SECRET + " "):
            with (
                self.subTest(secret),
                self.assertRaisesRegex(WebhookVerificationError, "not a webhook secret") as refused,
            ):
                verify_webhook(b"{}", {}, secret)
            self.assertEqual("invalid_secret", refused.exception.code)
