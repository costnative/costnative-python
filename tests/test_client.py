import asyncio
import base64
import datetime
import json
import unittest
from typing import Any

import httpx

from costnative import AsyncCostnative, Costnative, CostnativeError, ResponseInfo
from costnative._core import Operation
from costnative.models import ReportGrouping

from .fake_api import BASE_URL, TOKEN, AsyncThings, FakeApi, Thing, Things, json_response, problem, thing


def sent(api: FakeApi) -> dict[str, Any]:
    return json.loads(api.requests[-1].content)


class RequestTests(unittest.TestCase):
    def test_a_request_carries_the_token(self) -> None:
        api = FakeApi(json_response(200, thing()))
        Things(api.client()).get("thg_1")
        self.assertEqual(f"Bearer {TOKEN}", api.requests[0].headers["Authorization"])
        self.assertEqual("application/json", api.requests[0].headers["Accept"])

    def test_a_request_without_a_body_names_no_content_type(self) -> None:
        # The API reads a Content-Type as the promise of a body and answers an empty one with 400.
        api = FakeApi(json_response(200, thing()))
        Things(api.client()).sync("thg_1")
        self.assertNotIn("Content-Type", api.requests[0].headers)

    def test_each_create_sends_a_key_of_its_own_and_only_a_create(self) -> None:
        api = FakeApi(*[json_response(201, thing())] * 2, json_response(200, thing()))
        things = Things(api.client(workspace_id="wsp_1"))
        things.create()
        things.create()
        things.sync("thg_1")
        first, second, action = (request.headers.get("Idempotency-Key") for request in api.requests)
        self.assertTrue(first and second)
        self.assertNotEqual(first, second)
        self.assertIsNone(action)

    def test_a_callers_key_is_sent_unchanged(self) -> None:
        api = FakeApi(json_response(201, thing()), json_response(201, thing()))
        Things(api.client(workspace_id="wsp_1")).create(idempotency_key="nightly")
        asyncio.run(AsyncThings(api.async_client(workspace_id="wsp_1")).create(idempotency_key="nightly"))
        self.assertEqual(["nightly"] * 2, [request.headers["Idempotency-Key"] for request in api.requests])

    def test_a_query_leaves_out_what_is_not_set_and_repeats_a_list(self) -> None:
        operation: Operation[None] = Operation("things.search", "GET", "/v1/things", {})
        api = FakeApi(httpx.Response(204))
        query = {
            "search": None,
            "ids": ["a b", "c&d"],
            "isOpen": False,
            "from": datetime.date(2026, 9, 1),
            "limit": 0,
        }
        api.client()._send(operation, query=query)
        self.assertEqual("ids=a+b&ids=c%26d&isOpen=false&from=2026-09-01&limit=0", api.requests[0].url.query.decode())

    def test_an_id_stays_in_its_one_segment(self) -> None:
        for given, path in (("a/b", "a%2Fb"), ("a?b", "a%3Fb"), ("..a", "..a"), ("a b%", "a%20b%25")):
            with self.subTest(given):
                api = FakeApi(httpx.Response(204))
                Things(api.client()).delete(given)
                self.assertEqual(f"/v1/things/{path}", api.requests[0].url.raw_path.decode())

    def test_an_id_that_would_reach_another_route_is_refused_before_it_is_sent(self) -> None:
        for given in ("", ".", ".."):
            with self.subTest(given):
                api = FakeApi()
                with self.assertRaisesRegex(ValueError, "things.delete"):
                    Things(api.client()).delete(given)
                with self.assertRaisesRegex(ValueError, "things.delete"):
                    asyncio.run(AsyncThings(api.async_client()).delete(given))
                self.assertEqual([], api.requests)

    def test_the_token_is_in_no_representation(self) -> None:
        api = FakeApi()
        for client in (api.client(), api.async_client()):
            self.assertNotIn(TOKEN, repr(client))
            self.assertNotIn(TOKEN, repr(vars(client)["_settings"]))


class WorkspaceTests(unittest.TestCase):
    def test_a_call_that_names_none_uses_the_clients(self) -> None:
        api = FakeApi(*[json_response(201, thing())] * 2)
        things = Things(api.client(workspace_id="wsp_1"))
        things.create()
        self.assertEqual("wsp_1", sent(api)["workspaceId"])
        things.create(workspace_id="wsp_2")
        self.assertEqual("wsp_2", sent(api)["workspaceId"])

    def test_a_call_with_neither_is_refused_before_it_is_sent(self) -> None:
        api = FakeApi()
        with self.assertRaisesRegex(ValueError, "workspace"):
            Things(api.client()).create()
        with self.assertRaisesRegex(ValueError, "workspace"):
            asyncio.run(AsyncThings(api.async_client()).create())
        self.assertEqual([], api.requests)


class VersionTests(unittest.TestCase):
    def test_an_object_keeps_the_version_it_came_with_and_a_write_sends_it(self) -> None:
        api = FakeApi(json_response(200, thing(), {"ETag": '"7"'}), httpx.Response(204))
        things = Things(api.client())
        things.delete("thg_1", if_match=things.get("thg_1").etag)
        self.assertEqual('"7"', api.requests[1].headers["If-Match"])

    def test_the_etag_of_an_object_from_a_list_is_refused_rather_than_ignored(self) -> None:
        api = FakeApi()
        for etag in (Thing("thg_1").etag, ""):
            with self.subTest(etag), self.assertRaisesRegex(ValueError, "if_match"):
                Things(api.client()).delete("thg_1", if_match=etag)
        self.assertEqual([], api.requests)

    def test_a_write_without_it_sends_no_condition(self) -> None:
        api = FakeApi(httpx.Response(204))
        Things(api.client()).delete("thg_1")
        self.assertNotIn("If-Match", api.requests[0].headers)


class AnswerTests(unittest.TestCase):
    def test_response_info_holds_what_the_answer_says_beside_its_body(self) -> None:
        headers = {"ETag": '"7"', "X-Request-Id": "req_9", "Idempotent-Replayed": "true"}
        api = FakeApi(json_response(201, thing(), headers))
        info = ResponseInfo()
        Things(api.client(workspace_id="wsp_1")).create(response_info=info)
        self.assertEqual(ResponseInfo(201, "req_9", '"7"', True), info)

    def test_response_info_is_filled_for_an_error_and_empty_again_without_an_answer(self) -> None:
        api = FakeApi(problem(404, "not_found"), httpx.ReadTimeout("late"))
        info = ResponseInfo()
        things = Things(api.client())
        with self.assertRaises(CostnativeError):
            things.get("thg_1", response_info=info)
        self.assertEqual((404, "req_1"), (info.status, info.request_id))
        with self.assertRaises(CostnativeError):
            things.get("thg_1", response_info=info)
        self.assertEqual(ResponseInfo(), info)

    def test_two_bodies_are_told_apart_by_their_status(self) -> None:
        class Other(Thing):
            pass

        operation: Operation[Thing | Other] = Operation(
            "things.put", "PUT", "/v1/things", {200: Thing.from_dict, 202: Other.from_dict}
        )
        api = FakeApi(json_response(200, thing()), json_response(202, thing()))
        client = api.client()
        self.assertEqual([Thing, Other], [type(client._send(operation)) for _ in range(2)])

    def test_an_answer_the_client_cannot_read_is_its_one_error(self) -> None:
        for answer in (httpx.Response(200, text="<html>"), json_response(200, {}), json_response(200, [])):
            with self.subTest(answer.text), self.assertRaisesRegex(CostnativeError, "read") as raised:
                Things(FakeApi(answer).client()).get("thg_1")
            self.assertEqual(200, raised.exception.status)

    def test_a_field_a_later_release_adds_is_left_out(self) -> None:
        grouping = ReportGrouping.from_dict({"dimension": "tag", "key": "team", "addedLater": True})
        self.assertEqual({"dimension": "tag", "key": "team"}, grouping.to_dict())

    def test_a_redirect_is_not_followed_so_the_token_never_reaches_its_target(self) -> None:
        api = FakeApi(httpx.Response(302, headers={"Location": "https://elsewhere.test/"}))
        with self.assertRaises(CostnativeError) as raised:
            Things(api.client()).get("thg_1")
        self.assertEqual((302, 1), (raised.exception.status, len(api.requests)))


class MessageTests(unittest.TestCase):
    def test_the_message_adds_the_field_errors_the_detail_leaves_out(self) -> None:
        entry = {"field": "title", "reason": "A title is needed.", "code": "title_required"}
        general = {"field": None, "reason": "viewCosts", "code": "missing_capability"}
        cases: dict[str, tuple[httpx.Response, str]] = {
            "a field": (
                problem(400, "x", detail="Refused.", errors=[entry]),
                "400 x: Refused.; title: A title is needed.",
            ),
            "one the detail states": (
                problem(400, "x", detail="So: a title is needed.", errors=[entry]),
                "400 x: So: a title is needed.",
            ),
            "one the detail repeats": (
                problem(400, "x", detail="A title is needed.", errors=[entry]),
                "400 x: title: A title is needed.",
            ),
            "one reason on two fields": (
                problem(
                    400,
                    "x",
                    detail="Pick one",
                    errors=[
                        {"field": "start", "reason": "Pick one"},
                        {"field": "range", "reason": "pick one"},
                        {"field": "end", "reason": "Too late"},
                    ],
                ),
                "400 x: start, range: Pick one; end: Too late",
            ),
            "one of no field": (problem(403, "x", detail="No.", errors=[general]), "403 x: No.; viewCosts"),
            "only a title": (problem(409, "x"), "409 x: Problem"),
            "a proxy's page": (httpx.Response(400, text=" bad gateway \n"), "400: bad gateway"),
            "nothing": (httpx.Response(400), "400"),
        }
        for name, (answer, text) in cases.items():
            with self.subTest(name), self.assertRaises(CostnativeError) as raised:
                Things(FakeApi(answer).client()).get("thg_1")
            request = " (request req_1)" if "X-Request-Id" in answer.headers else ""
            self.assertEqual(f"costnative: {text}{request}", str(raised.exception))

    def test_a_missing_capability_is_read_from_params_and_from_the_reason_of_an_older_api(self) -> None:
        prose = "The token lacks a capability."
        for name, entry in {
            "params": {"reason": prose, "params": {"capability": "viewCosts"}},
            "no params": {"reason": "viewCosts"},
            "other params": {"reason": "viewCosts", "params": {"addedLater": "x"}},
            "params of another shape": {"reason": "viewCosts", "params": ["capability"]},
        }.items():
            with self.subTest(name):
                refused = problem(403, "forbidden", errors=[{"field": None, "code": "missing_capability", **entry}])
                error = CostnativeError.from_response(refused)
                self.assertEqual("viewCosts", error.missing_capability)

    def test_a_field_error_carries_the_values_of_the_refusal(self) -> None:
        values = {"limit": "maxConnections", "allowed": "3"}
        entries = [{"field": None, "reason": "Too many.", "code": "plan_limit_reached", "params": values}]
        error = CostnativeError.from_response(
            problem(422, "limit_exceeded", errors=[*entries, {"field": "name", "reason": "Taken."}])
        )
        self.assertEqual([values, {}], [entry.params for entry in error.field_errors])
        self.assertEqual(2, len(set(error.field_errors)))

    def test_a_problem_of_another_shape_still_raises(self) -> None:
        for body in ([], "text", {"code": 7, "errors": "none", "detail": None}, {"errors": [None, {"field": 1}]}):
            with self.subTest(body), self.assertRaises(CostnativeError) as raised:
                Things(FakeApi(json_response(400, body)).client()).get("thg_1")
            self.assertEqual((400, ""), (raised.exception.status, raised.exception.code))


class ClosingTransport(httpx.MockTransport):
    closed = False

    def close(self) -> None:
        self.closed = True

    async def aclose(self) -> None:
        self.closed = True


class WithOptionsTests(unittest.TestCase):
    def test_a_copy_changes_what_it_is_given_and_keeps_the_rest(self) -> None:
        api = FakeApi(*[json_response(201, thing())] * 3)
        client = api.client(workspace_id="wsp_1", user_agent="my-app/1", agent="a/1", max_retries=1)
        copy = client.with_options(workspace_id="wsp_2", timeout=5).with_options(max_retries=0)
        self.assertEqual(("wsp_1", "wsp_2", BASE_URL), (client.workspace_id, copy.workspace_id, copy.base_url))
        self.assertEqual(
            (5, 0, "my-app/1"), (copy._settings.timeout, copy._settings.max_retries, copy._settings.user_agent)
        )
        self.assertEqual(1, client._settings.max_retries)
        Things(copy).create()
        self.assertEqual("wsp_2", sent(api)["workspaceId"])
        self.assertEqual("a/1", api.requests[-1].headers["Agent-Client"])
        Things(copy.with_options(agent="b/2")).create()
        self.assertEqual("b/2", api.requests[-1].headers["Agent-Client"])

    def test_the_timeout_reaches_httpx(self) -> None:
        api = FakeApi()
        for client in (api.client(), api.async_client()):
            self.assertEqual(30, client._settings.timeout)
            self.assertEqual(5, client.with_options(timeout=5)._settings.timeout)

    def test_closing_a_copy_leaves_the_originals_connections_open(self) -> None:
        def answer(_: httpx.Request) -> httpx.Response:
            return json_response(200, thing())

        transport = ClosingTransport(answer)
        client = Costnative(TOKEN, transport=transport)
        with client.with_options(workspace_id="wsp_2").with_options(workspace_id="wsp_3") as copy:
            Things(copy).get("thg_1")
        self.assertFalse(transport.closed)
        client.close()
        self.assertTrue(transport.closed)

    def test_closing_an_async_copy_leaves_the_originals_connections_open(self) -> None:
        async def run() -> tuple[bool, bool]:
            transport = ClosingTransport(lambda _: json_response(200, thing()))
            async with AsyncCostnative(TOKEN, transport=transport) as client:
                async with client.with_options(workspace_id="wsp_2") as copy:
                    await AsyncThings(copy).get("thg_1")
                open_after_copy = not transport.closed
            return open_after_copy, transport.closed

        self.assertEqual((True, True), asyncio.run(run()))


class FileTests(unittest.TestCase):
    def test_files_are_sent_as_parts(self) -> None:
        operation: Operation[None] = Operation("things.upload", "POST", "/v1/things/files", {})
        api = FakeApi(httpx.Response(204))
        api.client()._send(operation, files=[("file", ("costs.csv", base64.b64decode("YSxi"), "text/csv"))])
        self.assertIn(b'name="file"; filename="costs.csv"', api.requests[0].content)
        self.assertTrue(api.requests[0].headers["Content-Type"].startswith("multipart/form-data; boundary="))
