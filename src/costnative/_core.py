"""What every generated method runs on: the call it makes, its answer and its pages."""

from __future__ import annotations

import math
import uuid
from collections.abc import AsyncIterator, Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, field, replace
from typing import Any, Generic, Protocol, TypeVar, cast
from urllib.parse import quote

import httpx

from ._errors import CostnativeConnectionError, CostnativeError
from ._transport import (
    IDEMPOTENCY_KEY,
    IF_MATCH,
    TIME_LIMIT,
    AsyncRetryTransport,
    AsyncShared,
    RetryLimits,
    RetryTransport,
    Shared,
    environment_proxy,
)
from ._version import __version__
from .types import UNSET, RequestFiles, Unset

DEFAULT_BASE_URL = "https://api.costnative.com"
DEFAULT_TIMEOUT = 30.0
DEFAULT_MAX_RETRIES = 3
# One per-minute window, the longest a per-minute refusal takes to clear. A single longer wait means the
# token's hourly quota is spent, and the 429 is raised at once rather than held for most of an hour.
DEFAULT_MAX_RATE_LIMIT_WAIT = 60.0
USER_AGENT = f"costnative-python/{__version__}"

DATA_VERSION = "dataVersion"

_LOOPBACK_HOSTS = frozenset({"localhost", "127.0.0.1", "::1"})

T = TypeVar("T")
Item = TypeVar("Item")
Item_co = TypeVar("Item_co", covariant=True)


@dataclass(slots=True)
class ResponseInfo:
    """What an answer says beside its body. Pass one as ``response_info``, and the call fills it, for an
    error's answer too. It is empty again when no answer arrives."""

    status: int = 0
    """The HTTP status, which tells two successes of one operation apart."""
    request_id: str = ""
    """The ``X-Request-Id`` to quote to support."""
    etag: str | None = None
    """The version of the object the call read or wrote, for ``if_match``."""
    is_replayed: bool = False
    """Whether this is the first answer to an earlier call under the same ``Idempotency-Key``: this one
    created nothing more."""


def _fill(info: ResponseInfo, response: httpx.Response | None) -> None:
    headers = httpx.Headers() if response is None else response.headers
    info.status = 0 if response is None else response.status_code
    info.request_id = headers.get("X-Request-Id", "")
    info.etag = headers.get("ETag")
    info.is_replayed = headers.get("Idempotent-Replayed") == "true"


@dataclass(frozen=True, slots=True)
class Operation(Generic[T]):
    """What the API's contract says about one operation, besides its arguments."""

    name: str
    method: str
    path: str
    # How the body of each success is read. Empty for an operation that answers nothing.
    answers: Mapping[int, Callable[[Any], T]]
    idempotent: bool = False
    versioned: bool = False
    # The most items a page of it holds. None when the contract does not say.
    largest_page: int | None = None
    # Whether a page takes the version of the data an earlier one was read from.
    pins_data: bool = False


class _Page(Protocol[Item_co]):
    @property
    def data(self) -> Sequence[Item_co]: ...


PageT = TypeVar("PageT", bound=_Page[Any])


@dataclass(frozen=True, slots=True)
class _Call(Generic[T]):
    """One operation with its arguments, ready to send."""

    operation: Operation[T]
    url: str
    headers: dict[str, str]
    json: Any
    files: RequestFiles | None
    # The seconds each attempt may take, 0 for no limit.
    timeout: float

    def request(self, client: httpx.Client | httpx.AsyncClient) -> httpx.Request:
        return client.build_request(
            self.operation.method,
            self.url,
            headers=self.headers,
            json=self.json,
            files=self.files or None,
            extensions={TIME_LIMIT: self.timeout} if self.timeout else None,
        )

    def after(self, body: Mapping[str, Any], read: set[str]) -> _Call[T] | None:
        """The call for the page after ``body``, None after the last one. ``read`` holds the URLs of the pages
        read so far, and this call's joins it. Only the query comes from the
        page's link: its host and path are the API's view of itself, while this call's have already
        reached it, and the token goes only where the client was pointed."""
        links = body.get("links")
        following = links.get("next") if isinstance(links, dict) else None
        if not isinstance(following, str) or not following:
            return None
        query = httpx.URL(following).query.decode("ascii")
        if self.operation.pins_data and DATA_VERSION not in httpx.QueryParams(query):
            # The API's links carry the version only once a request sent it. Without it, a sync that lands
            # between two pages moves the rows, so that one repeats or is skipped.
            meta = body.get("meta")
            version = meta.get(DATA_VERSION) if isinstance(meta, dict) else None
            query = f"{httpx.QueryParams(query).add(DATA_VERSION, version)}" if version else query
        url = f"{self.url.partition('?')[0]}?{query}"
        read.add(self.url)
        if url in read:
            raise CostnativeError(200, detail="the list links to a page it already answered, so it has no end")
        return replace(self, url=url)


def _query_values(value: Any) -> Iterator[str]:
    if isinstance(value, Unset) or value is None:
        return
    if isinstance(value, (list, tuple)):
        for item in cast("Sequence[Any]", value):
            yield from _query_values(item)
    elif isinstance(value, bool):
        yield "true" if value else "false"
    else:
        yield str(value)


def _route(operation: Operation[Any], ids: Sequence[str]) -> str:
    """The operation's path with the ids in it."""
    path, rest = "", operation.path
    for given in ids:
        before, _, rest = rest.partition("{")
        name, _, rest = rest.partition("}")
        if not given:
            # The path without the ID is another route: GET /v1/things/ lists.
            raise ValueError(f"costnative: {operation.name} needs a {name}")
        if given in (".", ".."):
            # The server, and most HTTP stacks, remove such a segment before routing, so DELETE
            # /v1/teams/t/members/.. would reach DELETE /v1/teams/t and delete the team; escaping cannot
            # hold it, because an encoded dot is decoded before dot segments are removed.
            raise ValueError(
                f"costnative: refusing {operation.name}: a {name} of . or .. would send the request to another route"
            )
        path += before + quote(given, safe="")
    return path + rest


def _checked_base_url(base_url: str) -> str:
    """The base URL without its trailing slashes, refused when it would send the token in clear."""
    try:
        url = httpx.URL(base_url)
    except httpx.InvalidURL as error:
        raise ValueError(f"costnative: base URL {base_url!r} is not a URL: {error}") from error
    if url.scheme in ("", "http", "https") and not url.host:
        raise ValueError(f"costnative: base URL {base_url!r} has no host; write it as https://<host>")
    if url.scheme == "https" or (url.scheme == "http" and url.host in _LOOPBACK_HOSTS):
        return base_url.rstrip("/")
    raise ValueError(
        f"costnative: base URL {base_url!r} must use https, because the API token travels with every request; "
        "plain http is allowed only for localhost, 127.0.0.1 and ::1"
    )


def _checked_token(token: str) -> str:
    """The token without the white space around it, as a file or a secret written with ``echo`` ends in a line
    break. The refusal never quotes it: an HTTP library would, and the error reaches a log."""
    token = token.strip()
    if not token:
        raise ValueError("costnative: an API token is needed; create one in Costnative and pass it here")
    if not all("!" <= character <= "~" for character in token):
        raise ValueError("costnative: the API token holds a character no token has; copy it again")
    return token


def _checked_timeout(seconds: float) -> float:
    if not 0 <= seconds < math.inf:
        raise ValueError(
            f"costnative: a timeout of {seconds} is none: give the seconds an attempt may take, or 0 for no limit"
        )
    return seconds


@dataclass(frozen=True, slots=True)
class Settings:
    api_token: str = field(repr=False)
    workspace_id: str | None
    base_url: str
    timeout: float
    max_retries: int
    max_rate_limit_wait: float
    user_agent: str | None
    agent: str | None

    def checked(self) -> Settings:
        return replace(
            self,
            api_token=_checked_token(self.api_token),
            base_url=_checked_base_url(self.base_url),
            timeout=_checked_timeout(self.timeout),
        )

    @property
    def headers(self) -> dict[str, str]:
        marker = {"Agent-Client": self.agent} if self.agent else {}
        return {
            "Authorization": f"Bearer {self.api_token}",
            "User-Agent": f"{self.user_agent} {USER_AGENT}" if self.user_agent else USER_AGENT,
            "Accept": "application/json",
            **marker,
        }

    @property
    def limits(self) -> RetryLimits:
        return RetryLimits(self.max_retries, self.max_rate_limit_wait)


class BaseClient:
    """What the two clients share: a call is built and its answer read in one way."""

    _settings: Settings

    @property
    def base_url(self) -> str:
        """The URL every request goes to."""
        return self._settings.base_url

    @property
    def workspace_id(self) -> str | None:
        """The workspace of a call that names none."""
        return self._settings.workspace_id

    def __repr__(self) -> str:
        return f"{type(self).__name__}(base_url={self.base_url!r}, workspace_id={self.workspace_id!r})"

    def _needed_workspace(self, given: str | Unset) -> str:
        """The workspace of a call that needs one."""
        workspace = given or self.workspace_id
        if not workspace:
            raise ValueError("costnative: this call is for one workspace: pass workspace_id, or give the client one")
        return workspace

    def _default_workspace(self, given: str | Unset) -> str | Unset:
        """The workspace of a call that can also be about all of them."""
        return given or self.workspace_id or UNSET

    def _call(
        self,
        operation: Operation[T],
        *,
        ids: Sequence[str] = (),
        query: Mapping[str, Any] | None = None,
        json: Any = None,
        files: RequestFiles | None = None,
        if_match: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
    ) -> _Call[T]:
        headers: dict[str, str] = {}
        if if_match is None or if_match == "":
            # Sent without it, the write would apply whatever the version.
            raise ValueError(
                f"costnative: the if_match of {operation.name} is empty: an object read from a list carries no etag, "
                "so read it by its id, or leave if_match out to write whatever the version"
            )
        if not isinstance(if_match, Unset):
            headers[IF_MATCH] = if_match
        if operation.idempotent:
            # A fresh key for every create, so that a retry is answered with the first response instead of
            # creating twice.
            headers[IDEMPOTENCY_KEY] = idempotency_key or str(uuid.uuid4())
        url = self.base_url + _route(operation, ids)
        pairs: list[tuple[str, str | int | float | bool | None]] = [
            (name, text) for name, value in (query or {}).items() for text in _query_values(value)
        ]
        if pairs:
            url += f"?{httpx.QueryParams(pairs)}"
        limit = self._settings.timeout if timeout is None else _checked_timeout(timeout)
        return _Call(operation, url, headers, json, files, limit)

    def _paged(
        self, operation: Operation[T], query: Mapping[str, Any], ids: Sequence[str], timeout: float | None
    ) -> _Call[T]:
        """The first page of a list, as large as the API serves unless the call says otherwise."""
        limit = query.get("limit", UNSET)
        if isinstance(limit, Unset) and operation.largest_page:
            query = {**query, "limit": operation.largest_page}
        return self._call(operation, ids=ids, query=query, timeout=timeout)


def _failed(error: httpx.RequestError) -> CostnativeConnectionError:
    is_timeout = isinstance(error, httpx.TimeoutException)
    return CostnativeConnectionError(
        str(error) or ("the attempt ran out of time" if is_timeout else "the connection was lost"),
        is_timeout=is_timeout,
    )


def _body(response: httpx.Response) -> Any:
    try:
        return response.json()
    except ValueError as error:
        raise _unreadable(response) from error


def _unreadable(response: httpx.Response) -> CostnativeError:
    return CostnativeError(
        response.status_code,
        detail="the answer is not one this client can read",
        request_id=response.headers.get("X-Request-Id", ""),
    )


def _accept(response: httpx.Response, info: ResponseInfo | None) -> None:
    if info is not None:
        _fill(info, response)
    # A redirect is no answer either: following it would carry the token to another host, or in clear.
    if response.status_code >= 300:
        raise CostnativeError.from_response(response)


def _read(operation: Operation[T], response: httpx.Response, body: Any) -> T:
    # A success the contract does not name is read as its first one.
    reader = operation.answers.get(response.status_code) or next(iter(operation.answers.values()))
    try:
        answer = reader(body)
    except (AttributeError, KeyError, TypeError, ValueError) as error:
        raise _unreadable(response) from error
    if operation.versioned:
        cast(Any, answer).etag = response.headers.get("ETag")
    return answer


def _answer(operation: Operation[T], response: httpx.Response, info: ResponseInfo | None) -> T:
    _accept(response, info)
    if not operation.answers:
        # Any other success is not the API's: a proxy's page would pass for a deletion that never ran.
        if response.status_code != httpx.codes.NO_CONTENT:
            raise _unreadable(response)
        return cast(T, None)
    return _read(operation, response, _body(response))


class SyncBase(BaseClient):
    def __init__(self, settings: Settings, transport: httpx.BaseTransport | None) -> None:
        self._settings = settings = settings.checked()
        self._transport = transport or httpx.HTTPTransport(proxy=environment_proxy(settings.base_url))
        self._http = httpx.Client(
            headers=settings.headers,
            # Each call carries its own, in TIME_LIMIT.
            timeout=None,
            transport=RetryTransport(self._transport, settings.limits),
        )

    def close(self) -> None:
        """Closes the client's connections. A copy made by ``with_options`` leaves them open."""
        self._http.close()

    def _shared(self) -> httpx.BaseTransport:
        return self._transport if isinstance(self._transport, Shared) else Shared(self._transport)

    def _exchange(self, call: _Call[Any]) -> httpx.Response:
        try:
            response = self._http.send(call.request(self._http), stream=True)
            try:
                response.read()
            except httpx.RequestError:
                # The status of an error says more than the connection lost while its text arrived.
                if response.status_code < 400:
                    raise
            finally:
                response.close()
            return response
        except httpx.RequestError as error:
            raise _failed(error) from error

    def _send(
        self,
        operation: Operation[T],
        *,
        ids: Sequence[str] = (),
        query: Mapping[str, Any] | None = None,
        json: Any = None,
        files: RequestFiles | None = None,
        if_match: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> T:
        if response_info is not None:
            _fill(response_info, None)
        call = self._call(
            operation,
            ids=ids,
            query=query,
            json=json,
            files=files,
            if_match=if_match,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return _answer(operation, self._exchange(call), response_info)


class AsyncBase(BaseClient):
    def __init__(self, settings: Settings, transport: httpx.AsyncBaseTransport | None) -> None:
        self._settings = settings = settings.checked()
        self._transport = transport or httpx.AsyncHTTPTransport(proxy=environment_proxy(settings.base_url))
        self._http = httpx.AsyncClient(
            headers=settings.headers,
            # Each call carries its own, in TIME_LIMIT.
            timeout=None,
            transport=AsyncRetryTransport(self._transport, settings.limits),
        )

    async def close(self) -> None:
        """Closes the client's connections. A copy made by ``with_options`` leaves them open."""
        await self._http.aclose()

    def _shared(self) -> httpx.AsyncBaseTransport:
        return self._transport if isinstance(self._transport, AsyncShared) else AsyncShared(self._transport)

    async def _exchange(self, call: _Call[Any]) -> httpx.Response:
        try:
            response = await self._http.send(call.request(self._http), stream=True)
            try:
                await response.aread()
            except httpx.RequestError:
                # The status of an error says more than the connection lost while its text arrived.
                if response.status_code < 400:
                    raise
            finally:
                await response.aclose()
            return response
        except httpx.RequestError as error:
            raise _failed(error) from error

    async def _send(
        self,
        operation: Operation[T],
        *,
        ids: Sequence[str] = (),
        query: Mapping[str, Any] | None = None,
        json: Any = None,
        files: RequestFiles | None = None,
        if_match: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> T:
        if response_info is not None:
            _fill(response_info, None)
        call = self._call(
            operation,
            ids=ids,
            query=query,
            json=json,
            files=files,
            if_match=if_match,
            idempotency_key=idempotency_key,
            timeout=timeout,
        )
        return _answer(operation, await self._exchange(call), response_info)


class Pages(Generic[Item, PageT]):
    """A list, read page by page as you iterate it: over its items, or over whole pages with ``pages()``.

    Nothing is sent before the first item is asked for, and each new iteration reads the list again.
    """

    def __init__(self, client: SyncBase, call: _Call[PageT]) -> None:
        self._client = client
        self._call = call

    def __iter__(self) -> Iterator[Item]:
        for page in self.pages():
            yield from page.data

    def pages(self) -> Iterator[PageT]:
        """Each page as the API answers it, with what it says beside its items."""
        call: _Call[PageT] | None = self._call
        read: set[str] = set()
        while call is not None:
            response = self._client._exchange(call)
            _accept(response, None)
            body = _body(response)
            page = _read(call.operation, response, body)
            yield page
            # An empty page ends the list even when it links on, so a wrong link cannot keep it going.
            call = call.after(body, read) if page.data else None


class AsyncPages(Generic[Item, PageT]):
    """A list, read page by page as you iterate it with ``async for``: over its items, or over whole pages
    with ``pages()``.

    Nothing is sent before the first item is asked for, and each new iteration reads the list again.
    """

    def __init__(self, client: AsyncBase, call: _Call[PageT]) -> None:
        self._client = client
        self._call = call

    async def __aiter__(self) -> AsyncIterator[Item]:
        async for page in self.pages():
            for item in page.data:
                yield item

    async def pages(self) -> AsyncIterator[PageT]:
        """Each page as the API answers it, with what it says beside its items."""
        call: _Call[PageT] | None = self._call
        read: set[str] = set()
        while call is not None:
            response = await self._client._exchange(call)
            _accept(response, None)
            body = _body(response)
            page = _read(call.operation, response, body)
            yield page
            # An empty page ends the list even when it links on, so a wrong link cannot keep it going.
            call = call.after(body, read) if page.data else None


class Resource:
    """The operations of one resource, as an attribute of ``Costnative``."""

    def __init__(self, client: SyncBase) -> None:
        self._client = client


class AsyncResource:
    """The operations of one resource, as an attribute of ``AsyncCostnative``."""

    def __init__(self, client: AsyncBase) -> None:
        self._client = client
