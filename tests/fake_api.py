"""A scripted stand-in for the API: each request gets the next response, and every request is kept.

The hand-written half of the client is tested on operations of its own, one for each way a request is
built, so that a renamed operation of the API never touches these tests.
"""

from __future__ import annotations

import json
from collections.abc import Callable, Mapping
from typing import Any, Self

import attrs
import httpx

from costnative import UNSET, AsyncCostnative, AsyncPages, Costnative, Pages, ResponseInfo, Unset
from costnative._core import AsyncResource, Operation, Resource

BASE_URL = "https://api.costnative.test"
TOKEN = "cf_test_token"

Reply = httpx.Response | Callable[[httpx.Request], httpx.Response] | Exception


def json_response(status: int, body: Any, headers: Mapping[str, str] | None = None) -> httpx.Response:
    return httpx.Response(
        status, content=json.dumps(body).encode(), headers={"Content-Type": "application/json", **(headers or {})}
    )


def problem(status: int, code: str, headers: Mapping[str, str] | None = None, **fields: Any) -> httpx.Response:
    body = {"type": "about:blank", "title": "Problem", "status": status, "code": code, "isRetryable": False, **fields}
    return httpx.Response(
        status,
        content=json.dumps(body).encode(),
        headers={"Content-Type": "application/problem+json; charset=utf-8", "X-Request-Id": "req_1", **(headers or {})},
    )


def thing(thing_id: str = "thg_1") -> dict[str, Any]:
    return {"id": thing_id}


def things_page(ids: list[str], next_link: str | None = None, **more: Any) -> httpx.Response:
    return json_response(200, {"links": {"next": next_link}, "data": [thing(thing_id) for thing_id in ids], **more})


@attrs.define
class Thing:
    id: str
    etag: str | None = attrs.field(init=False, default=None)

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        return cls(id=src_dict["id"])


@attrs.define
class ThingPage:
    data: list[Thing]

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        return cls(data=[Thing.from_dict(item) for item in src_dict["data"]])


GET: Operation[Thing] = Operation("things.get", "GET", "/v1/things/{thingId}", {200: Thing.from_dict}, versioned=True)
LIST: Operation[ThingPage] = Operation(
    "things.list", "GET", "/v1/things", {200: ThingPage.from_dict}, largest_page=100, pins_data=True
)
PARTS: Operation[ThingPage] = Operation(
    "things.list_parts", "GET", "/v1/things/{thingId}/parts", {200: ThingPage.from_dict}
)
CREATE: Operation[Thing] = Operation(
    "things.create", "POST", "/v1/things", {201: Thing.from_dict}, idempotent=True, versioned=True
)
SYNC: Operation[Thing] = Operation("things.sync", "POST", "/v1/things/{thingId}/sync", {200: Thing.from_dict})
UPDATE: Operation[Thing] = Operation(
    "things.update", "PATCH", "/v1/things/{thingId}", {200: Thing.from_dict}, versioned=True
)
DELETE: Operation[None] = Operation("things.delete", "DELETE", "/v1/things/{thingId}", {})


class Things(Resource):
    def get(self, thing_id: str, *, timeout: float | None = None, response_info: ResponseInfo | None = None) -> Thing:
        return self._client._send(GET, ids=(thing_id,), timeout=timeout, response_info=response_info)

    def list(
        self, *, workspace_id: str | Unset = UNSET, limit: int | Unset = UNSET, timeout: float | None = None
    ) -> Pages[Thing, ThingPage]:
        query = {"workspaceId": self._client._default_workspace(workspace_id), "limit": limit}
        return Pages(self._client, self._client._paged(LIST, query, (), timeout))

    def list_parts(self, thing_id: str) -> Pages[Thing, ThingPage]:
        return Pages(self._client, self._client._paged(PARTS, {}, (thing_id,), None))

    def create(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        idempotency_key: str | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Thing:
        body = {"workspaceId": self._client._needed_workspace(workspace_id)}
        return self._client._send(CREATE, json=body, idempotency_key=idempotency_key, response_info=response_info)

    def sync(self, thing_id: str) -> Thing:
        return self._client._send(SYNC, ids=(thing_id,))

    def update(self, thing_id: str, *, if_match: str | None | Unset = UNSET) -> Thing:
        return self._client._send(UPDATE, ids=(thing_id,), json={"name": "a"}, if_match=if_match)

    def delete(self, thing_id: str, *, if_match: str | None | Unset = UNSET) -> None:
        return self._client._send(DELETE, ids=(thing_id,), if_match=if_match)


class AsyncThings(AsyncResource):
    async def get(
        self, thing_id: str, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> Thing:
        return await self._client._send(GET, ids=(thing_id,), timeout=timeout, response_info=response_info)

    def list(
        self, *, workspace_id: str | Unset = UNSET, limit: int | Unset = UNSET, timeout: float | None = None
    ) -> AsyncPages[Thing, ThingPage]:
        query = {"workspaceId": self._client._default_workspace(workspace_id), "limit": limit}
        return AsyncPages(self._client, self._client._paged(LIST, query, (), timeout))

    async def create(self, *, workspace_id: str | Unset = UNSET, idempotency_key: str | None = None) -> Thing:
        body = {"workspaceId": self._client._needed_workspace(workspace_id)}
        return await self._client._send(CREATE, json=body, idempotency_key=idempotency_key)

    async def sync(self, thing_id: str) -> Thing:
        return await self._client._send(SYNC, ids=(thing_id,))

    async def update(self, thing_id: str, *, if_match: str | None | Unset = UNSET) -> Thing:
        return await self._client._send(UPDATE, ids=(thing_id,), json={"name": "a"}, if_match=if_match)

    async def delete(self, thing_id: str, *, if_match: str | None | Unset = UNSET) -> None:
        return await self._client._send(DELETE, ids=(thing_id,), if_match=if_match)


class FakeApi:
    def __init__(self, *replies: Reply) -> None:
        self.replies = list(replies)
        self.requests: list[httpx.Request] = []

    def handle(self, request: httpx.Request) -> httpx.Response:
        self.requests.append(request)
        reply = self.replies.pop(0)
        if isinstance(reply, Exception):
            raise reply
        if callable(reply):
            return reply(request)
        # A copy, so one scripted response can answer several requests and several tests.
        return httpx.Response(reply.status_code, headers=reply.headers, content=reply.content)

    async def handle_async(self, request: httpx.Request) -> httpx.Response:
        await request.aread()
        return self.handle(request)

    def client(self, token: str = TOKEN, *, base_url: str = BASE_URL, **options: Any) -> Costnative:
        return Costnative(token, base_url=base_url, transport=httpx.MockTransport(self.handle), **options)

    def async_client(self, token: str = TOKEN, *, base_url: str = BASE_URL, **options: Any) -> AsyncCostnative:
        return AsyncCostnative(token, base_url=base_url, transport=httpx.MockTransport(self.handle_async), **options)
