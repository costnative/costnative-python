"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource
from .._values import sent_day
from ..models.change_event import ChangeEvent
from ..models.change_event_page import ChangeEventPage
from ..types import UNSET, Unset

_LIST: Operation[ChangeEventPage] = Operation(
    "change_events.list",
    "GET",
    "/v1/change-events",
    {200: ChangeEventPage.from_dict},
    largest_page=100,
)


class ChangeEventsResource(Resource):
    """The operations of ``client.change_events``."""

    def list(
        self,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[ChangeEvent, ChangeEventPage]:
        """List change events.

        Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
        first: production deployments and merged pull requests from GitHub, and commitments starting or ending
        on the bill. A commitment's events list only where the workspace reads its whole connection, because a
        commitment discounts accounts beyond the one holding it. The pages hold at most the range's 2,000
        newest events; a shorter range reaches older ones. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/change-events`.

        Args:
            start_date: The first UTC day listed, inclusive.
            end_date: The last UTC day listed, inclusive.
            workspace_id: The workspace whose change events are listed. Left out, it is the client's
                `workspace_id`.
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
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncChangeEventsResource(AsyncResource):
    """The operations of ``client.change_events``."""

    def list(
        self,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[ChangeEvent, ChangeEventPage]:
        """List change events.

        Returns the changes the workspace's connections reported whose UTC day falls in the range, newest
        first: production deployments and merged pull requests from GitHub, and commitments starting or ending
        on the bill. A commitment's events list only where the workspace reads its whole connection, because a
        commitment discounts accounts beyond the one holding it. The pages hold at most the range's 2,000
        newest events; a shorter range reaches older ones. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/change-events`.

        Args:
            start_date: The first UTC day listed, inclusive.
            end_date: The last UTC day listed, inclusive.
            workspace_id: The workspace whose change events are listed. Left out, it is the client's
                `workspace_id`.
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
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
