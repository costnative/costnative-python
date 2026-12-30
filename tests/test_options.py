"""The options and errors the Go, Python and TypeScript clients share, held to their one table.

The table is the Go client's testdata/client-options.json, copied here unchanged.
"""

import asyncio
import contextlib
import http.server
import inspect
import json
import pathlib
import threading
import traceback
import unittest
from collections.abc import AsyncIterator, Callable, Iterator, Mapping
from typing import Any
from unittest import mock

import httpx

from costnative import AsyncCostnative, Costnative, CostnativeConnectionError, CostnativeError, _core, _transport

from .fake_api import AsyncThings, FakeApi, Reply, Things, json_response, thing

TABLE = json.loads((pathlib.Path(__file__).parent / "client-options.json").read_text(encoding="utf-8"))
TESTS = {
    "notFound": "is_not_found",
    "conflict": "is_conflict",
    "preconditionFailed": "is_precondition_failed",
    "rateLimited": "is_rate_limited",
    "missingCapability": "is_missing_capability",
    "planUpgradeRequired": "is_plan_upgrade_required",
    "idempotencyKeyReused": "is_idempotency_key_reused",
    "unauthorized": "is_unauthorized",
    "forbidden": "is_forbidden",
    "agentWritesDisabled": "is_agent_writes_disabled",
}
FIELDS = {
    "code": "code",
    "detail": "detail",
    "traceId": "trace_id",
    "requestId": "request_id",
    "isRetryable": "is_retryable",
    "retryAfterSeconds": "retry_after",
    "missingCapability": "missing_capability",
}
CALLS: dict[str, tuple[str, dict[str, Any]]] = {
    "read": ("get", {}),
    "create": ("create", {"workspace_id": "wsp_1"}),
    "action": ("sync", {}),
    "update": ("update", {}),
    "updateIfMatch": ("update", {"if_match": '"1"'}),
    "delete": ("delete", {}),
    "deleteIfMatch": ("delete", {"if_match": '"1"'}),
    "deleteWithEmptyIfMatch": ("delete", {"if_match": ""}),
    "readWithoutId": ("get", {}),
}


class Listener(http.server.ThreadingHTTPServer):
    """A real server on this machine, because a mock transport shows no redirect being followed."""

    asked = 0
    answer: tuple[int, str] = (200, "")


class Redirecting(http.server.BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        server = self.server
        assert isinstance(server, Listener)
        server.asked += 1
        self.rfile.read(int(self.headers.get("Content-Length", 0)))
        status, location = server.answer
        self.send_response(status)
        self.send_header("Location", location)
        self.send_header("Content-Length", "0")
        self.end_headers()

    do_POST = do_GET

    def log_message(self, format: str, *args: object) -> None:
        pass


@contextlib.contextmanager
def listening() -> Iterator[Listener]:
    with Listener(("127.0.0.1", 0), Redirecting) as server:
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        try:
            yield server
        finally:
            server.shutdown()
            thread.join()


class Cut(httpx.SyncByteStream, httpx.AsyncByteStream):
    """A body whose connection breaks before its end."""

    def __iter__(self) -> Iterator[bytes]:
        yield b'{"id":'
        raise httpx.RemoteProtocolError("the server closed the connection")

    async def __aiter__(self) -> AsyncIterator[bytes]:
        for chunk in self:
            yield chunk


def reply(stated: Mapping[str, Any]) -> Reply:
    if stated.get("lost"):
        return httpx.RemoteProtocolError("the server closed the connection")
    if stated.get("timeout"):
        return httpx.ReadTimeout("the read timed out")
    status, headers = stated["status"], stated.get("headers", {})
    if "problem" in stated:
        return json_response(status, stated["problem"], {"Content-Type": "application/problem+json", **headers})
    if "cut" in stated:
        return lambda _: httpx.Response(status, headers=headers, stream=Cut())
    if "json" in stated:
        return json_response(status, stated["json"], headers)
    if "html" in stated or "empty" in stated:
        return httpx.Response(status, html=stated.get("html", ""), headers=headers)
    if "text" in stated or status >= 400:
        return httpx.Response(status, text=stated.get("text", "unavailable"), headers=headers)
    return httpx.Response(status, headers=headers) if status == 204 else json_response(status, thing(), headers)


def options_of(case: Mapping[str, Any]) -> dict[str, Any]:
    names = {
        "maxRetries": "max_retries",
        "maxRateLimitWaitSeconds": "max_rate_limit_wait",
        "timeoutSeconds": "timeout",
    }
    return {option: case[name] for name, option in names.items() if name in case}


class OptionTableTests(unittest.TestCase):
    def test_both_clients_take_exactly_the_options_the_table_names(self) -> None:
        for client in (Costnative, AsyncCostnative):
            taken = inspect.signature(client).parameters
            self.assertEqual({option["python"] for option in TABLE["options"]}, set(taken))
            for option in TABLE["options"]:
                with self.subTest(option["name"], client=client.__name__):
                    default = taken[option["python"]].default
                    if option.get("required"):
                        self.assertIs(inspect.Parameter.empty, default)
                    else:
                        self.assertEqual(option.get("default", option.get("defaultSeconds")), default)

    def test_a_client_is_made_or_refused_as_the_table_says(self) -> None:
        for case in TABLE["construct"]:
            token = case.get("token", "key")
            options = options_of(case) | ({"base_url": case["baseUrl"]} if "baseUrl" in case else {})
            for name in ("client", "async_client"):
                with self.subTest(case["name"], client=name):
                    api = FakeApi(json_response(200, thing()))
                    make: Callable[..., Any] = getattr(api, name)
                    if case.get("refused"):
                        with self.assertRaises(ValueError) as refused:
                            make(token, **{"base_url": _core.DEFAULT_BASE_URL, **options})
                        if secret := case.get("token", "").strip():
                            self.assertNotIn(secret, "".join(traceback.format_exception(refused.exception)))
                        self.assertEqual([], api.requests)
                        continue
                    client = make(token, **{"base_url": _core.DEFAULT_BASE_URL, **options})
                    if name == "client":
                        Things(client).get("thg_1")
                    else:
                        asyncio.run(AsyncThings(client).get("thg_1"))
                    self.assertEqual(httpx.URL(case["url"]), api.requests[0].url)
                    sent = api.requests[0].headers["Authorization"]
                    self.assertEqual(case.get("authorization", sent), sent)

    def test_the_user_agent_names_the_program_before_the_client(self) -> None:
        for case in TABLE["userAgent"]:
            with self.subTest(case["name"]):
                api = FakeApi(json_response(200, thing()))
                Things(api.client(user_agent=case["userAgent"])).get("thg_1")
                self.assertEqual(case["prefix"] + _core.USER_AGENT, api.requests[0].headers["User-Agent"])

    def test_an_agent_is_marked_as_the_table_says(self) -> None:
        for case in TABLE["agents"]:
            with self.subTest(case["name"]):
                api = FakeApi(json_response(200, thing()))
                Things(api.client(agent=case["agent"], user_agent=case.get("userAgent"))).get("thg_1")
                self.assertEqual(case["agent"], api.requests[0].headers.get("Agent-Client"))

    def test_a_call_runs_and_fails_as_the_table_says(self) -> None:
        for case in TABLE["calls"]:
            method, arguments = CALLS[case["send"]]
            if "callTimeoutSeconds" in case:
                arguments = {**arguments, "timeout": case["callTimeoutSeconds"]}
            ids = [] if method == "create" else ["" if case["send"] == "readWithoutId" else "thg_1"]

            def send(api: FakeApi, options: dict[str, Any], method: str = method, ids: list[str] = ids) -> None:
                getattr(Things(api.client(**options)), method)(*ids, **arguments)  # noqa: B023

            def send_async(api: FakeApi, options: dict[str, Any], method: str = method, ids: list[str] = ids) -> None:
                asyncio.run(getattr(AsyncThings(api.async_client(**options)), method)(*ids, **arguments))  # noqa: B023

            for name, run, seam, stand_in in (
                ("sync", send, "_sleep", mock.Mock()),
                ("async", send_async, "_async_sleep", mock.AsyncMock()),
            ):
                with self.subTest(case["name"], client=name), mock.patch.object(_transport, seam, stand_in):
                    api = FakeApi(*map(reply, case["replies"]))
                    if case.get("refused"):
                        with self.assertRaises(ValueError):
                            run(api, options_of(case))
                        self.assertEqual([], api.requests)
                        continue
                    raised: CostnativeError | None = None
                    try:
                        run(api, options_of(case))
                    except CostnativeError as error:
                        raised = error

                    self.assertEqual(case["attempts"], len(api.requests))
                    self.assertLessEqual(len({sent.headers.get("Idempotency-Key") for sent in api.requests}), 1)
                    self.check_limit(case.get("limitSeconds"), api.requests)
                    waits = [call.args[0] for call in stand_in.call_args_list]
                    self.assertEqual(len(case["waits"]), len(waits), waits)
                    for stated, waited in zip(case["waits"], waits, strict=True):
                        if stated is not None:
                            self.assertEqual(stated, waited)
                    self.check(case.get("failure"), raised)

    def check_limit(self, limit: float | None, sent: list[httpx.Request]) -> None:
        """Holds each attempt to the seconds the transport was handed for its next step, 0 for no limit."""
        for request in sent if limit is not None else ():
            for step in ("connect", "write", "read", "pool"):
                left = request.extensions["timeout"][step]
                if limit:
                    self.assertAlmostEqual(limit, left, delta=5)
                else:
                    self.assertIsNone(left)

    def test_no_redirect_is_followed(self) -> None:
        for case in TABLE["redirects"]:
            method, arguments = CALLS[case["send"]]
            ids = [] if method == "create" else ["thg_1"]
            for name in ("sync", "async"):
                with self.subTest(case["name"], client=name), listening() as target, listening() as api:
                    port = target.server_address[1]
                    origin = {"path": "", "port": f"http://127.0.0.1:{port}", "host": f"http://localhost:{port}"}[
                        case["to"]
                    ]
                    api.answer = (case["status"], f"{origin}/elsewhere")
                    base_url = f"http://127.0.0.1:{api.server_address[1]}"
                    with self.assertRaises(CostnativeError) as raised:
                        if name == "sync":
                            with Costnative("key", base_url=base_url) as client:
                                getattr(Things(client), method)(*ids, **arguments)
                        else:
                            asyncio.run(self.redirected(base_url, method, ids, arguments))
                    detail = case["detail"].replace("{target}", origin)
                    self.check({"status": case["status"], "detail": detail}, raised.exception)
                    self.assertEqual((1, 0), (api.asked, target.asked))

    def test_a_list_without_an_end_fails(self) -> None:
        for case in TABLE["lists"]:
            links = [f"https://api.test/v1/things{case['links'][i % len(case['links'])]}" for i in range(10)]
            pages = [json_response(200, {"links": {"next": link}, "data": [thing()]}) for link in links]
            for name in ("sync", "async"):
                with self.subTest(case["name"], client=name):
                    api = FakeApi(*pages)
                    with self.assertRaises(CostnativeError) as raised:
                        if name == "sync":
                            list(Things(api.client(workspace_id="wsp_1")).list())
                        else:
                            asyncio.run(self.listed(api))
                    self.check({"status": 200, "detail": case["detail"]}, raised.exception)
                    self.assertEqual(case["requests"], len(api.requests))

    async def listed(self, api: FakeApi) -> None:
        async with api.async_client(workspace_id="wsp_1") as client:
            async for _ in AsyncThings(client).list():
                pass

    async def redirected(self, base_url: str, method: str, ids: list[str], arguments: dict[str, Any]) -> None:
        async with AsyncCostnative("key", base_url=base_url) as client:
            await getattr(AsyncThings(client), method)(*ids, **arguments)

    def check(self, stated: Mapping[str, Any] | None, raised: CostnativeError | None) -> None:
        if stated is None:
            self.assertIsNone(raised)
            return
        assert raised is not None
        if "connection" in stated:
            assert isinstance(raised, CostnativeConnectionError)
            self.assertEqual((0, stated["connection"]["timeout"]), (raised.status, raised.is_timeout))
            self.assertIsInstance(raised.__cause__, httpx.RequestError)
            return
        self.assertNotIsInstance(raised, CostnativeConnectionError)
        self.assertEqual(stated["status"], raised.status)
        for name, field in FIELDS.items():
            if name in stated:
                self.assertEqual(stated[name], getattr(raised, field), field)
        if "fieldErrors" in stated:
            entries = [(entry.field, entry.reason, entry.code) for entry in raised.field_errors]
            wanted = [(entry["field"], entry["reason"], entry.get("code", "")) for entry in stated["fieldErrors"]]
            self.assertEqual(wanted, entries)
        if "message" in stated:
            self.assertEqual(stated["message"], str(raised))
        if "hasCode" in stated:
            self.assertTrue(raised.has_code(stated["hasCode"]))
            self.assertFalse(raised.has_code("another"))
        if "is" in stated:
            self.assertEqual(
                {TESTS[name] for name in stated["is"]}, {test for test in TESTS.values() if getattr(raised, test)}
            )
