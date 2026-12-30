"""Verify a Costnative webhook delivery and read its body.

Costnative signs every delivery the Standard Webhooks way, with ``webhook-id``, ``webhook-timestamp`` and
``webhook-signature``::

    from costnative.webhooks import WebhookVerificationError, verify_webhook

    try:
        event = verify_webhook(request.body, request.headers, secret)
    except WebhookVerificationError:
        return 400
    if event["type"] == "budget_alert":
        ...
"""

from __future__ import annotations

import base64
import datetime
import hashlib
import hmac
import json
import re
from collections.abc import Mapping
from typing import Any, TypedDict

__all__ = [
    "WEBHOOK_ID_HEADER",
    "WEBHOOK_SIGNATURE_HEADER",
    "WEBHOOK_TIMESTAMP_HEADER",
    "WEBHOOK_TOLERANCE",
    "WebhookEvent",
    "WebhookLinks",
    "WebhookVerificationError",
    "verify_webhook",
]

WEBHOOK_TOLERANCE = datetime.timedelta(minutes=5)
"""How far ``webhook-timestamp`` may be from now, either way: the five minutes the Standard
Webhooks libraries hold to, beyond which a delivery is refused as a replay."""

WEBHOOK_ID_HEADER = "webhook-id"
WEBHOOK_TIMESTAMP_HEADER = "webhook-timestamp"
WEBHOOK_SIGNATURE_HEADER = "webhook-signature"

_SECRET_PREFIX = "whsec_"
_SIGNATURE_V1 = "v1,"
_INVALID_TIMESTAMP = "invalid_timestamp"
_NOT_WHOLE_SECONDS = "webhook-timestamp is not whole Unix seconds"
_EPOCH = datetime.datetime.fromtimestamp(0, datetime.UTC)
# The form the Standard Webhooks libraries take: whsec_ and standard base64 with its padding, of a key
# this many bytes long.
_KEY_BYTES = range(24, 65)
_PADDED_BASE64 = re.compile(r"(?:[A-Za-z0-9+/]{4})*(?:[A-Za-z0-9+/]{2}==|[A-Za-z0-9+/]{3}=)?")


class WebhookLinks(TypedDict):
    """Where a delivery's event opens: ``console``, its page in the Costnative console, and
    ``api``, the Public API route that reads its object, ``None`` where no route does."""

    console: str
    api: str | None


class WebhookEvent(TypedDict):
    """The body of a webhook delivery. ``data`` holds the event's own fields, which depend on
    ``type``, as the webhooks page documents for each type."""

    type: str
    schemaVersion: int
    subject: str
    content: str
    htmlContent: str
    timestamp: str
    notificationChannelId: str
    deliveryId: str | None
    eventId: str | None
    occurredAt: str
    isTest: bool
    data: dict[str, Any]
    links: WebhookLinks


class WebhookVerificationError(Exception):
    """A delivery :func:`verify_webhook` refused; ``code`` says why.

    ``invalid_secret``: the secret is not ``whsec_`` followed by padded base64 of 24 to 64 bytes.
    ``missing_signature``: no ``webhook-signature``. ``missing_header``: ``webhook-signature``
    without ``webhook-id`` or ``webhook-timestamp``. ``invalid_timestamp``: not whole Unix seconds.
    ``timestamp_out_of_tolerance``: more than :data:`WEBHOOK_TOLERANCE` from now.
    ``signature_mismatch``: no signature matches the secret, or the body was changed.
    ``invalid_body``: the signature matched, but the body is not a JSON object.
    """

    def __init__(self, code: str, message: str) -> None:
        super().__init__(message)
        self.code = code


def verify_webhook(
    body: bytes | str,
    headers: Mapping[str, str],
    secret: str,
    *,
    now: datetime.datetime | None = None,
) -> WebhookEvent:
    """Check that a webhook delivery came from Costnative and return its body.

    Pass the request body exactly as received, before any JSON decoding, the request's headers in
    any case, and the webhook's signing secret as Costnative showed it, ``whsec_`` followed by base64. Every signature
    ``webhook-signature`` carries is checked, so a delivery signed during a secret rotation verifies
    with either secret, and one whose ``webhook-timestamp`` is more than :data:`WEBHOOK_TOLERANCE`
    from ``now`` is refused.

    :raises WebhookVerificationError: the delivery is not one Costnative signed with this secret, or the
        secret is not a webhook secret.
    """
    raw = body.encode() if isinstance(body, str) else body
    lowered = {name.lower(): value for name, value in headers.items()}
    _verify_signature(raw, lowered, secret, now or datetime.datetime.now(datetime.UTC))
    try:
        event: WebhookEvent = json.loads(raw)
    except ValueError as error:
        raise WebhookVerificationError("invalid_body", f"the body is not a webhook event: {error}") from error
    if not isinstance(event, dict):
        raise WebhookVerificationError("invalid_body", "the body is not a webhook event")
    return event


def _signing_key(secret: str) -> bytes:
    """The bytes a webhook secret stands for. Any other text is refused rather than used as a key, because a
    mistyped secret would otherwise read as a wrong signature."""
    encoded = secret.removeprefix(_SECRET_PREFIX)
    if encoded != secret and _PADDED_BASE64.fullmatch(encoded):
        key = base64.b64decode(encoded)
        if len(key) in _KEY_BYTES:
            return key
    raise WebhookVerificationError(
        "invalid_secret", "not a webhook secret: it is whsec_ followed by base64, as Costnative shows it"
    )


def _verify_signature(body: bytes, headers: Mapping[str, str], secret: str, now: datetime.datetime) -> None:
    key = _signing_key(secret)
    signatures = headers.get(WEBHOOK_SIGNATURE_HEADER, "")
    if not signatures:
        raise WebhookVerificationError("missing_signature", "the request carries no webhook-signature")

    message_id = headers.get(WEBHOOK_ID_HEADER, "")
    timestamp = headers.get(WEBHOOK_TIMESTAMP_HEADER, "")
    if not message_id or not timestamp:
        raise WebhookVerificationError(
            "missing_header", "webhook-signature came without webhook-id or webhook-timestamp"
        )
    if not re.fullmatch(r"-?[0-9]+", timestamp):
        raise WebhookVerificationError(_INVALID_TIMESTAMP, _NOT_WHOLE_SECONDS)
    try:
        sent = int(timestamp)
    except ValueError as error:  # more digits than int() reads
        raise WebhookVerificationError(_INVALID_TIMESTAMP, _NOT_WHOLE_SECONDS) from error
    if not -(2**63) <= sent < 2**63:
        raise WebhookVerificationError(_INVALID_TIMESTAMP, _NOT_WHOLE_SECONDS)
    # In seconds, since a datetime holds no year past 9999 and raises on one.
    if abs((now - _EPOCH).total_seconds() - sent) > WEBHOOK_TOLERANCE.total_seconds():
        raise WebhookVerificationError("timestamp_out_of_tolerance", "webhook-timestamp is too far from now")

    # surrogatepass: a server that decodes headers with surrogateescape hands on an undecodable byte
    # as a surrogate, which plain UTF-8 refuses to encode.
    signed = message_id.encode("utf-8", "surrogatepass") + b"." + timestamp.encode() + b"." + body
    expected = hmac.new(key, signed, hashlib.sha256).digest()
    for entry in signatures.split():
        if not entry.startswith(_SIGNATURE_V1):
            continue
        try:
            actual = base64.b64decode(entry[len(_SIGNATURE_V1) :], validate=True)
        except ValueError:  # not base64, or not ASCII, which binascii.Error does not cover
            continue
        if hmac.compare_digest(actual, expected):
            return
    raise WebhookVerificationError("signature_mismatch", "no signature matches the secret")
