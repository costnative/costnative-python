"""How a request travels: again after a failure that can pass, and through the proxy the environment names."""

from __future__ import annotations

import asyncio
import random
import time
import urllib.request
from collections.abc import AsyncIterator, Awaitable, Callable, Iterator, Mapping
from dataclasses import dataclass

import httpx

from ._errors import asked_wait, is_edge_not_found

# The request was refused on this side, so nothing was sent and sending it again changes nothing.
_NEVER_SENT = (httpx.LocalProtocolError, httpx.UnsupportedProtocol)

IDEMPOTENCY_KEY = "Idempotency-Key"
IF_MATCH = "If-Match"

BASE_DELAY = 1.0
MAX_DELAY = 30.0

# Seams the tests replace, so a retry never really waits.
_sleep: Callable[[float], None] = time.sleep
_async_sleep: Callable[[float], Awaitable[None]] = asyncio.sleep
_clock: Callable[[], float] = time.monotonic

# The request extension that holds the seconds each attempt of a call may take. A call without one has no limit.
TIME_LIMIT = "costnative.time_limit"


class _Left(Mapping[str, float]):
    """An attempt's timeouts, as httpcore reads them when a step begins: whatever the steps before it left.
    Four fixed ones would add up, and an attempt could take four times its limit."""

    def __init__(self, deadline: float) -> None:
        self._deadline = deadline

    def __getitem__(self, step: str) -> float:
        # Never 0, which a socket reads as "do not wait" and fails with an error that is no timeout.
        return max(self._deadline - _clock(), 0.001)

    def __iter__(self) -> Iterator[str]:
        return iter(("connect", "read", "write", "pool"))

    def __len__(self) -> int:
        return 4


def _started(request: httpx.Request) -> float | None:
    """The moment the attempt that starts now runs out of time, set as the timeouts of its steps too."""
    limit: float | None = request.extensions.get(TIME_LIMIT)
    if limit is None:
        return None
    deadline = _clock() + limit
    request.extensions["timeout"] = _Left(deadline)
    return deadline


def _in_time(deadline: float) -> None:
    if _clock() > deadline:
        raise httpx.ReadTimeout("the attempt ran out of time")


class _Bounded(httpx.SyncByteStream):
    """A body that ends with the attempt's time. httpcore takes a read's timeout once for the whole body, so
    without this a body that trickles in never runs out, and one that stalls can run over by what was left
    when it began."""

    def __init__(self, body: httpx.SyncByteStream, deadline: float) -> None:
        self._body = body
        self._deadline = deadline

    def __iter__(self) -> Iterator[bytes]:
        for chunk in self._body:
            _in_time(self._deadline)
            yield chunk

    def close(self) -> None:
        self._body.close()


class _AsyncBounded(httpx.AsyncByteStream):
    """The async counterpart of ``_Bounded``."""

    def __init__(self, body: httpx.AsyncByteStream, deadline: float) -> None:
        self._body = body
        self._deadline = deadline

    async def __aiter__(self) -> AsyncIterator[bytes]:
        async for chunk in self._body:
            _in_time(self._deadline)
            yield chunk

    async def aclose(self) -> None:
        await self._body.aclose()


@dataclass(frozen=True, slots=True)
class RetryLimits:
    """``max_retries`` of 0 or less turns every retry off, rate limits included, and ``max_rate_limit_wait``
    of 0 or less waits out no wait the API asks for."""

    max_retries: int
    max_rate_limit_wait: float


def _retryable(request: httpx.Request) -> bool:
    """Whether a request is safe to resend after a lost response or a 5xx. A POST triggers, so
    resending one the server may have run could run it twice unless it carries an Idempotency-Key,
    and a request with If-Match the server applied would be refused by its own now stale precondition.
    A PATCH sets the fields it names to the same values again, so it is resent as a PUT is.
    An unconditional DELETE is resent, and when the first attempt removed the object before its answer
    was lost, the resend's not-found is reported as the API answered it: a success made up here would
    also be reported for an id that never existed or that the token cannot see."""
    if IF_MATCH in request.headers:
        return False
    if request.method in ("GET", "HEAD", "PUT", "PATCH", "DELETE"):
        return True
    return request.method == "POST" and IDEMPOTENCY_KEY in request.headers


def _should_retry(request: httpx.Request, response: httpx.Response) -> bool:
    """A 429 is retried for every method: the rate limiter refuses a request before any endpoint runs
    it. A 404 that is the proxy's, not the API's, is retried as a 5xx is."""
    failed = response.status_code >= 500 or is_edge_not_found(response)
    return response.status_code == 429 or (failed and _retryable(request))


def _backoff(step: int) -> float:
    delay = min(BASE_DELAY * 2**step, MAX_DELAY)
    return delay + random.uniform(0, delay / 4)


class _RetryBudget:
    """One call's retries. A 429 is resent while the waits it asks for stay within ``max_rate_limit_wait``
    in all, whatever their count: under contention the API's limiter frees one slot at a time and answers
    each refusal with about a second, so a count would give up while the budget refills. Each wait
    counts at least a second, which ends a 429 that asks for none, as an intermediary's Retry-After: 0
    does. Server and connection errors keep their count of ``max_retries``, and one that asks for a
    single wait longer than ``max_rate_limit_wait`` ends the call."""

    def __init__(self, limits: RetryLimits) -> None:
        self._max_retries = limits.max_retries
        # Below zero, so that a wait of no length is past it too.
        self._longest = limits.max_rate_limit_wait if limits.max_rate_limit_wait > 0 else -1.0
        self._retries = 0
        # The waits the API did not ask for: the backoff's exponent, so a server error after rate
        # limits backs off from its first step.
        self._backoffs = 0
        self._rate_limited = 0.0
        self._ran_out = False

    def wait_after_timeout(self, request: httpx.Request) -> float | None:
        """The wait before resending an attempt that ran out of time. Three more tries would make the caller
        wait four times the limit. A create is worth one: the first may have made an object nobody then
        knows, and the same key answers with it."""
        if self._ran_out or request.method != "POST" or not _retryable(request):
            return None
        self._ran_out = True
        return self.wait(None)

    def wait(self, response: httpx.Response | None) -> float | None:
        """The wait before resending after ``response``, or after a lost connection when it is None;
        None when the call ends here."""
        limited = response is not None and response.status_code == 429
        if self._max_retries <= 0 or (not limited and self._retries >= self._max_retries):
            return None
        asked = None if response is None else asked_wait(response.headers)
        if asked is None:
            delay = _backoff(self._backoffs)
            self._backoffs += 1
        else:
            delay = asked
        if limited:
            counted = max(delay, 1.0)
            if self._rate_limited + counted > self._longest:
                return None
            self._rate_limited += counted
        else:
            self._retries += 1
            if asked is not None and asked > self._longest:
                return None
        return delay


class RetryTransport(httpx.BaseTransport):
    def __init__(self, inner: httpx.BaseTransport, limits: RetryLimits) -> None:
        self._inner = inner
        self._limits = limits

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        budget = _RetryBudget(self._limits)
        while True:
            try:
                deadline = _started(request)
                response = self._inner.handle_request(request)
            except httpx.TimeoutException:
                if (delay := budget.wait_after_timeout(request)) is None:
                    raise
            except _NEVER_SENT:
                raise
            except httpx.TransportError:
                if not _retryable(request) or (delay := budget.wait(None)) is None:
                    raise
            else:
                if not _should_retry(request, response) or (delay := budget.wait(response)) is None:
                    if deadline is not None and isinstance(response.stream, httpx.SyncByteStream):
                        response.stream = _Bounded(response.stream, deadline)
                    return response
                response.close()
            _sleep(delay)

    def close(self) -> None:
        self._inner.close()


class AsyncRetryTransport(httpx.AsyncBaseTransport):
    def __init__(self, inner: httpx.AsyncBaseTransport, limits: RetryLimits) -> None:
        self._inner = inner
        self._limits = limits

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        budget = _RetryBudget(self._limits)
        while True:
            try:
                deadline = _started(request)
                response = await self._inner.handle_async_request(request)
            except httpx.TimeoutException:
                if (delay := budget.wait_after_timeout(request)) is None:
                    raise
            except _NEVER_SENT:
                raise
            except httpx.TransportError:
                if not _retryable(request) or (delay := budget.wait(None)) is None:
                    raise
            else:
                if not _should_retry(request, response) or (delay := budget.wait(response)) is None:
                    if deadline is not None and isinstance(response.stream, httpx.AsyncByteStream):
                        response.stream = _AsyncBounded(response.stream, deadline)
                    return response
                await response.aclose()
            await _async_sleep(delay)

    async def aclose(self) -> None:
        await self._inner.aclose()


class Shared(httpx.BaseTransport):
    """The transport a ``with_options`` copy shares with its original, which closing the copy leaves open."""

    def __init__(self, inner: httpx.BaseTransport) -> None:
        self._inner = inner

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        return self._inner.handle_request(request)


class AsyncShared(httpx.AsyncBaseTransport):
    """The async counterpart of ``Shared``."""

    def __init__(self, inner: httpx.AsyncBaseTransport) -> None:
        self._inner = inner

    async def handle_async_request(self, request: httpx.Request) -> httpx.Response:
        return await self._inner.handle_async_request(request)


def environment_proxy(base_url: str) -> httpx.Proxy | None:
    """The proxy HTTPS_PROXY, HTTP_PROXY or ALL_PROXY names for ``base_url``, unless NO_PROXY covers its host.

    httpx reads these variables only for a client given no transport, and this client always gives it the
    retry transport, so it reads them here: without this, a client whose network allows only proxied
    traffic connects directly and fails. It reads the environment only, not the macOS or Windows system
    settings httpx's ``getproxies`` falls back to: the Go client reads only these variables, and
    ``proxy_bypass_environment`` applies NO_PROXY to a proxy the environment named, not to a system one.
    """
    url = httpx.URL(base_url)
    proxies = urllib.request.getproxies_environment()
    proxy = proxies.get(url.scheme) or proxies.get("all")
    # The host goes with its port, so an entry naming one (gw.corp:8443) covers that port only, as in httpx.
    host = url.host if url.port is None else f"{url.host}:{url.port}"
    # typeshed declares the function on macOS and Windows alone; urllib.request has it everywhere.
    bypassed = urllib.request.proxy_bypass_environment  # pyright: ignore[reportAttributeAccessIssue]
    if not proxy or bypassed(host, proxies):
        return None
    # A proxy named without a scheme is an HTTP proxy, as httpx and curl read it.
    return httpx.Proxy(proxy if "://" in proxy else f"http://{proxy}")
