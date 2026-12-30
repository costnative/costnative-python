"""What the shared table of test_options.py does not hold: odd headers, the backoff, contention and cancellation."""

import asyncio
import datetime
import math
import threading
import time
import unittest
from unittest import mock

import httpx

from costnative import Costnative, CostnativeError, _errors, _transport

from .fake_api import BASE_URL, TOKEN, AsyncThings, FakeApi, Things, json_response, problem, thing

FOUND = json_response(200, thing())
UNAVAILABLE = httpx.Response(503)


def rate_limited(retry_after: str) -> httpx.Response:
    return problem(429, "rate_limited", {"Retry-After": retry_after}, isRetryable=True)


class SlidingLog:
    """The Public API's limiter: a sliding log that answers a refusal with the time until its oldest
    hit leaves the window, at least a second, and records only the hits it allows. One request per
    100 ms stands for the token's budget here, with the Retry-After scaled 1:10."""

    WINDOW = 0.1

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.hits: list[float] = []

    def handle(self, request: httpx.Request) -> httpx.Response:
        with self.lock:
            now = time.monotonic()
            self.hits = [hit for hit in self.hits if now - hit < self.WINDOW]
            if self.hits:
                return rate_limited(str(max(math.ceil((self.hits[0] + self.WINDOW - now) * 10), 1)))
            self.hits.append(now)
        return json_response(200, thing())


class RetryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.sleep = mock.patch.object(_transport, "_sleep").start()
        self.async_sleep = mock.patch.object(_transport, "_async_sleep", mock.AsyncMock()).start()
        clock = datetime.datetime(2026, 10, 19, 12, tzinfo=datetime.UTC)
        mock.patch.object(_errors, "now", lambda: clock).start()
        self.addCleanup(mock.patch.stopall)

    def waits(self) -> list[float]:
        return [call.args[0] for call in self.sleep.call_args_list]

    def test_an_odd_retry_after_waits_zero_or_backs_off(self) -> None:
        cases = {
            "-5": (0.0, 0.0),
            "Mon, 19 Oct 2026 11:59:00 GMT": (0.0, 0.0),
            "Mon, 19 Oct 2026 12:00:30 GMT": (30.0, 30.0),
            # "-0000" is RFC 2822's "zone unknown", which parsedate_to_datetime returns without a tzinfo.
            "Mon, 19 Oct 2026 12:00:30 -0000": (30.0, 30.0),
            # A signed whole number is seconds. Anything else that is not an HTTP date backs off, as
            # the Go and TypeScript clients do.
            "+5": (5.0, 5.0),
            "soon": (1.0, 1.25),
            "1.5": (1.0, 1.25),
            "1,5": (1.0, 1.25),
            "1 5": (1.0, 1.25),
            "1.5.2026": (1.0, 1.25),
            "Mon, 19 Foo 2026 12:00:30 GMT": (1.0, 1.25),
        }
        for value, (low, high) in cases.items():
            with self.subTest(retry_after=value):
                self.sleep.reset_mock()
                Things(FakeApi(rate_limited(value), FOUND).client()).get("thg_1")
                (delay,) = self.waits()
                self.assertTrue(low <= delay <= high, delay)

    def test_the_backoff_doubles_from_one_second_to_thirty(self) -> None:
        api = FakeApi(*[UNAVAILABLE] * 7, FOUND)
        Things(api.client(max_retries=7)).get("thg_1")
        for delay, base in zip(self.waits(), (1, 2, 4, 8, 16, 30, 30), strict=True):
            self.assertTrue(base <= delay <= base * 1.25, delay)

    def test_a_server_error_after_rate_limits_backs_off_from_the_first_step(self) -> None:
        api = FakeApi(rate_limited("5"), rate_limited("5"), UNAVAILABLE, FOUND)
        Things(api.client()).get("thg_1")
        self.assertTrue(1.0 <= self.waits()[-1] <= 1.25, self.waits())

    def test_a_backoff_longer_than_the_longest_wait_is_still_waited(self) -> None:
        # The limit is on the waits the API asks for. A backoff of its own ends by its count.
        api = FakeApi(*[UNAVAILABLE] * 3, FOUND)
        Things(api.client(max_rate_limit_wait=1)).get("thg_1")
        self.assertEqual(3, len(self.waits()))

    def test_a_rate_limit_that_asks_for_no_wait_ends(self) -> None:
        api = FakeApi(*[rate_limited("0")] * 100)
        with self.assertRaises(CostnativeError) as raised:
            Things(api.client()).get("thg_1")
        self.assertTrue(raised.exception.is_rate_limited)
        self.assertEqual(61, len(api.requests))

    def test_a_retried_create_keeps_its_key_and_its_body(self) -> None:
        api = FakeApi(UNAVAILABLE, httpx.ConnectError("lost"), json_response(201, thing()))
        Things(api.client()).create(workspace_id="wsp_1")
        self.assertEqual(1, len({request.headers["Idempotency-Key"] for request in api.requests}))
        self.assertEqual({b'{"workspaceId":"wsp_1"}'}, {request.content.replace(b" ", b"") for request in api.requests})

    def test_a_resent_delete_that_finds_the_object_gone_raises_not_found(self) -> None:
        api = FakeApi(UNAVAILABLE, problem(404, "not_found"))
        with self.assertRaises(CostnativeError) as raised:
            Things(api.client()).delete("thg_1")
        self.assertTrue(raised.exception.is_not_found)

    def test_readers_contending_for_the_last_slots_all_get_through(self) -> None:
        # Ten readers race for one slot that frees every 100 ms, as Terraform's ten workers do for the
        # token's last requests, and each waits a tenth of what it is asked.
        client = Costnative(TOKEN, base_url=BASE_URL, transport=httpx.MockTransport(SlidingLog().handle))
        self.sleep.side_effect = lambda delay: time.sleep(delay / 10)
        failures: list[CostnativeError] = []

        def read() -> None:
            try:
                Things(client).get("thg_1")
            except CostnativeError as error:
                failures.append(error)

        readers = [threading.Thread(target=read) for _ in range(10)]
        for reader in readers:
            reader.start()
        for reader in readers:
            reader.join()
        self.assertEqual([], failures, f"{len(failures)} of 10 readers failed")

    def test_an_async_call_cancelled_during_a_wait_sends_nothing_more(self) -> None:
        async def cancelled(_delay: float) -> None:
            task = asyncio.current_task()
            assert task is not None
            task.cancel()
            await asyncio.sleep(0)

        self.async_sleep.side_effect = cancelled
        api = FakeApi(rate_limited("60"), FOUND)
        with self.assertRaises(asyncio.CancelledError):
            asyncio.run(AsyncThings(api.async_client()).get("thg_1"))
        self.assertEqual(1, len(api.requests))
