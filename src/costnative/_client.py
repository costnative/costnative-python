"""The two clients: every operation of the Public API, one resource an attribute."""

from __future__ import annotations

from dataclasses import replace
from typing import Self

import httpx

from ._api import AsyncResources, Resources
from ._core import (
    DEFAULT_BASE_URL,
    DEFAULT_MAX_RATE_LIMIT_WAIT,
    DEFAULT_MAX_RETRIES,
    DEFAULT_TIMEOUT,
    AsyncBase,
    Settings,
    SyncBase,
)


def _changed(
    settings: Settings,
    workspace_id: str | None,
    timeout: float | None,
    max_retries: int | None,
    max_rate_limit_wait: float | None,
    user_agent: str | None,
    agent: str | None,
) -> Settings:
    given = {
        "workspace_id": workspace_id,
        "timeout": timeout,
        "max_retries": max_retries,
        "max_rate_limit_wait": max_rate_limit_wait,
        "user_agent": user_agent,
        "agent": agent,
    }
    return replace(settings, **{name: value for name, value in given.items() if value is not None})


class Costnative(SyncBase, Resources):
    """The Costnative Public API, one attribute for each resource::

        client = Costnative(os.environ["COSTNATIVE_API_TOKEN"])
        for workspace in client.workspaces.list():
            print(workspace.name)

    :param api_token: an API token of Costnative. It travels with every request.
    :param workspace_id: the workspace of a list, a create or a report that names none.
    :param base_url: another host than api.costnative.com, for a test or a gateway. Plain http is accepted
        only for localhost, 127.0.0.1 and ::1.
    :param timeout: the seconds each attempt of a call may take, 0 for no limit. A call takes its own as
        ``timeout``. A create that gets no answer within them is sent once more under its idempotency
        key, which answers what the first attempt created. Any other call fails.
    :param max_retries: how often a call that can safely run twice is sent again after a server error or a
        lost connection. 0 turns every retry off, the waits for a rate limit included.
    :param max_rate_limit_wait: the seconds a call waits out rate limits in all, each wait counted as at
        least one. The next wait that would pass them raises at once. 0 waits out none.
    :param user_agent: names your program to the API, such as ``my-app/1.4.0``.
    :param agent: names the AI agent the requests come from, by its name and version, such as ``my-agent/1.0``.
        An organization's setting for AI agents applies to what it writes.
    :param transport: the httpx transport requests travel through, in place of one that uses the proxy
        ``HTTPS_PROXY``, ``HTTP_PROXY`` or ``ALL_PROXY`` names.
    :raises ValueError: the token is empty or holds a character no token has, it must not travel to
        ``base_url``, or ``timeout`` is negative.
    """

    def __init__(
        self,
        api_token: str,
        *,
        workspace_id: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        max_rate_limit_wait: float = DEFAULT_MAX_RATE_LIMIT_WAIT,
        user_agent: str | None = None,
        agent: str | None = None,
        transport: httpx.BaseTransport | None = None,
    ) -> None:
        settings = Settings(
            api_token, workspace_id, base_url, timeout, max_retries, max_rate_limit_wait, user_agent, agent
        )
        SyncBase.__init__(self, settings, transport)
        Resources.__init__(self, self)

    def with_options(
        self,
        *,
        workspace_id: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        max_rate_limit_wait: float | None = None,
        user_agent: str | None = None,
        agent: str | None = None,
    ) -> Costnative:
        """A copy of the client with these options changed. It shares this client's connections, which
        closing the copy leaves open."""
        changed = _changed(self._settings, workspace_id, timeout, max_retries, max_rate_limit_wait, user_agent, agent)
        return Costnative(
            changed.api_token,
            workspace_id=changed.workspace_id,
            base_url=changed.base_url,
            timeout=changed.timeout,
            max_retries=changed.max_retries,
            max_rate_limit_wait=changed.max_rate_limit_wait,
            user_agent=changed.user_agent,
            agent=changed.agent,
            transport=self._shared(),
        )

    def __enter__(self) -> Self:
        return self

    def __exit__(self, *_: object) -> None:
        self.close()


class AsyncCostnative(AsyncBase, AsyncResources):
    """``Costnative`` for asyncio: the same resources, methods and options. A call is awaited, and a list is
    read with ``async for``::

        async with AsyncCostnative(os.environ["COSTNATIVE_API_TOKEN"]) as client:
            async for workspace in client.workspaces.list():
                print(workspace.name)
    """

    def __init__(
        self,
        api_token: str,
        *,
        workspace_id: str | None = None,
        base_url: str = DEFAULT_BASE_URL,
        timeout: float = DEFAULT_TIMEOUT,
        max_retries: int = DEFAULT_MAX_RETRIES,
        max_rate_limit_wait: float = DEFAULT_MAX_RATE_LIMIT_WAIT,
        user_agent: str | None = None,
        agent: str | None = None,
        transport: httpx.AsyncBaseTransport | None = None,
    ) -> None:
        settings = Settings(
            api_token, workspace_id, base_url, timeout, max_retries, max_rate_limit_wait, user_agent, agent
        )
        AsyncBase.__init__(self, settings, transport)
        AsyncResources.__init__(self, self)

    def with_options(
        self,
        *,
        workspace_id: str | None = None,
        timeout: float | None = None,
        max_retries: int | None = None,
        max_rate_limit_wait: float | None = None,
        user_agent: str | None = None,
        agent: str | None = None,
    ) -> AsyncCostnative:
        """A copy of the client with these options changed. It shares this client's connections, which
        closing the copy leaves open."""
        changed = _changed(self._settings, workspace_id, timeout, max_retries, max_rate_limit_wait, user_agent, agent)
        return AsyncCostnative(
            changed.api_token,
            workspace_id=changed.workspace_id,
            base_url=changed.base_url,
            timeout=changed.timeout,
            max_retries=changed.max_retries,
            max_rate_limit_wait=changed.max_rate_limit_wait,
            user_agent=changed.user_agent,
            agent=changed.agent,
            transport=self._shared(),
        )

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, *_: object) -> None:
        await self.close()
