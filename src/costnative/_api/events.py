"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_instant
from ..models.event import Event
from ..models.event_page import EventPage
from ..models.event_type import EventType
from ..types import UNSET, Unset

_GET: Operation[Event] = Operation(
    "events.get", "GET", "/v1/events/{eventId}", {200: Event.from_dict}
)
_LIST: Operation[EventPage] = Operation(
    "events.list", "GET", "/v1/events", {200: EventPage.from_dict}, largest_page=100
)


class EventsResource(Resource):
    """The operations of ``client.events``."""

    def get(
        self,
        event_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Event:
        """Get event.

        Returns one event of the last 30 days with the data its webhook deliveries carry. An event the token
        may not read answers 404, as one that does not exist does. Needs a token with `viewWorkspace`; a
        workspace token reads one of its own workspace only.

        It sends `GET /v1/events/{eventId}`.

        Args:
            event_id: The event's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(event_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        types: builtins.list[EventType | str] | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        from_: datetime.datetime | None | Unset = UNSET,
        to: datetime.datetime | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Event, EventPage]:
        """List events.

        Returns the events of the last 30 days the token may read, newest first, each with the data its
        webhook deliveries carry, including events no webhook received. Each event is read as the object it
        reports: a workspace's events need its workspace, a connection's need the connections, billing events
        billing and audit events the audit log. A workspaceId that names no workspace of the organization
        answers 404. Needs a token with `viewWorkspace`; a workspace token lists its own workspace only.

        It sends `GET /v1/events`.

        Args:
            types: Only events of one of these types, such as `budget_alert`. Repeat the parameter for
                several. Left out, events of every type. At most 14 values.
            workspace_id: Only events that happened in this workspace. Left out, it is the client's
                `workspace_id`.
            from_: The first instant listed, included, as RFC 3339.
            to: The first instant not listed, as RFC 3339: an event at exactly this instant is left out, so
                one interval's to can be the next one's from without listing an event twice.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "types": types,
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "from": sent_instant("from_", from_),
                    "to": sent_instant("to", to),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncEventsResource(AsyncResource):
    """The operations of ``client.events``."""

    async def get(
        self,
        event_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Event:
        """Get event.

        Returns one event of the last 30 days with the data its webhook deliveries carry. An event the token
        may not read answers 404, as one that does not exist does. Needs a token with `viewWorkspace`; a
        workspace token reads one of its own workspace only.

        It sends `GET /v1/events/{eventId}`.

        Args:
            event_id: The event's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(event_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        types: builtins.list[EventType | str] | None | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        from_: datetime.datetime | None | Unset = UNSET,
        to: datetime.datetime | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Event, EventPage]:
        """List events.

        Returns the events of the last 30 days the token may read, newest first, each with the data its
        webhook deliveries carry, including events no webhook received. Each event is read as the object it
        reports: a workspace's events need its workspace, a connection's need the connections, billing events
        billing and audit events the audit log. A workspaceId that names no workspace of the organization
        answers 404. Needs a token with `viewWorkspace`; a workspace token lists its own workspace only.

        It sends `GET /v1/events`.

        Args:
            types: Only events of one of these types, such as `budget_alert`. Repeat the parameter for
                several. Left out, events of every type. At most 14 values.
            workspace_id: Only events that happened in this workspace. Left out, it is the client's
                `workspace_id`.
            from_: The first instant listed, included, as RFC 3339.
            to: The first instant not listed, as RFC 3339: an event at exactly this instant is left out, so
                one interval's to can be the next one's from without listing an event twice.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "types": types,
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "from": sent_instant("from_", from_),
                    "to": sent_instant("to", to),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
