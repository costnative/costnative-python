"""The time one attempt may take, against a real server on this machine: a mock transport passes over it."""

import asyncio
import contextlib
import http.server
import threading
import time
import unittest
from collections.abc import Iterator
from unittest import mock

import httpx

from costnative import AsyncCostnative, Costnative, CostnativeConnectionError, _transport

from .fake_api import AsyncThings, FakeApi, Things, json_response, things_page

LIMIT = 0.4


class Trickling(http.server.BaseHTTPRequestHandler):
    """Answers one byte at a time, each long before a read would run out of time, for ten seconds in all."""

    def do_GET(self) -> None:
        body = b'{"id": "thg_1"}'.ljust(100)
        self.send_response(200)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        with contextlib.suppress(OSError):
            for byte in body:
                self.wfile.write(bytes([byte]))
                time.sleep(0.1)

    def log_message(self, format: str, *args: object) -> None:
        pass


@contextlib.contextmanager
def trickling() -> Iterator[str]:
    with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Trickling) as server:
        server.daemon_threads = True
        server.block_on_close = False
        thread = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01})
        thread.start()
        try:
            yield f"http://127.0.0.1:{server.server_address[1]}"
        finally:
            server.shutdown()
            thread.join()


class TimeoutTests(unittest.TestCase):
    def test_an_answer_that_trickles_in_runs_out_of_time(self) -> None:
        def send(base_url: str) -> None:
            with Costnative("key", base_url=base_url, timeout=LIMIT) as client:
                Things(client).get("thg_1")

        def send_async(base_url: str) -> None:
            async def run() -> None:
                async with AsyncCostnative("key", base_url=base_url, timeout=LIMIT) as client:
                    await AsyncThings(client).get("thg_1")

            asyncio.run(run())

        for name, run in (("sync", send), ("async", send_async)):
            with self.subTest(client=name), trickling() as base_url:
                started = time.monotonic()
                with self.assertRaises(CostnativeConnectionError) as raised:
                    run(base_url)
                self.assertTrue(raised.exception.is_timeout)
                self.assertLess(time.monotonic() - started, 5)

    def test_every_step_of_an_attempt_gets_what_the_steps_before_it_left(self) -> None:
        now = [100.0]
        left: list[float] = []

        def slow(request: httpx.Request) -> httpx.Response:
            for step in ("pool", "connect", "write", "read"):
                left.append(request.extensions["timeout"].get(step))
                now[0] += 4
            return json_response(200, {"id": "thg_1"})

        with mock.patch.object(_transport, "_clock", lambda: now[0]):
            Things(FakeApi(slow).client(timeout=10)).get("thg_1")

        self.assertEqual([10, 6, 2], left[:3])
        # Not 0 or less, which a socket reads as no wait at all and fails with an error that is no timeout.
        self.assertGreater(left[3], 0)
        self.assertLess(left[3], 0.1)

    def test_a_list_reads_each_of_its_pages_under_the_limit_of_the_call(self) -> None:
        api = FakeApi(things_page(["thg_1"], "https://api.costnative.com/v1/things?page=2"), things_page(["thg_2"]))
        self.assertEqual(2, len(list(Things(api.client()).list(timeout=100))))
        for request in api.requests:
            self.assertAlmostEqual(100, request.extensions["timeout"]["read"], delta=5)

    def test_a_timeout_that_is_no_number_of_seconds_is_refused(self) -> None:
        for timeout in (-1, float("nan"), float("inf")):
            with self.subTest(timeout), self.assertRaisesRegex(ValueError, "0 for no limit"):
                FakeApi().client(timeout=timeout)
