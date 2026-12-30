"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from ..models.me import Me

_GET: Operation[Me] = Operation("me.get", "GET", "/v1/me", {200: Me.from_dict})


class MeResource(Resource):
    """The operations of ``client.me``."""

    def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> Me:
        """Get current token info.

        Returns the organization, the workspace and the capabilities of the token that sends the request, and
        the workspace to use when none is named. Needs any valid token.

        It sends `GET /v1/me`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(_GET, timeout=timeout, response_info=response_info)


class AsyncMeResource(AsyncResource):
    """The operations of ``client.me``."""

    async def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> Me:
        """Get current token info.

        Returns the organization, the workspace and the capabilities of the token that sends the request, and
        the workspace to use when none is named. Needs any valid token.

        It sends `GET /v1/me`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, timeout=timeout, response_info=response_info
        )
