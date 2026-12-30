"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list, sent_day
from ..models.create_note_request import CreateNoteRequest
from ..models.note import Note
from ..models.note_category import NoteCategory
from ..models.note_context_entry import NoteContextEntry
from ..models.note_page import NotePage
from ..models.note_source import NoteSource
from ..models.update_note_request import UpdateNoteRequest
from ..types import UNSET, Unset

_CREATE: Operation[Note] = Operation(
    "notes.create",
    "POST",
    "/v1/notes",
    {201: Note.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation("notes.delete", "DELETE", "/v1/notes/{noteId}", {})
_GET: Operation[Note] = Operation(
    "notes.get", "GET", "/v1/notes/{noteId}", {200: Note.from_dict}, versioned=True
)
_LIST: Operation[NotePage] = Operation(
    "notes.list", "GET", "/v1/notes", {200: NotePage.from_dict}, largest_page=100
)
_UPDATE: Operation[Note] = Operation(
    "notes.update", "PATCH", "/v1/notes/{noteId}", {200: Note.from_dict}, versioned=True
)


class NotesResource(Resource):
    """The operations of ``client.notes``."""

    def create(
        self,
        *,
        text: str,
        workspace_id: str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        cost_report_ids: builtins.list[str] | None | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        url: None | str | Unset = UNSET,
        context: Sequence[NoteContextEntry | Mapping[str, Any]] | None | Unset = UNSET,
        occurred_at: datetime.datetime | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        category: None | NoteCategory | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        is_resolved: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Create note.

        Pins a dated note to one to ten of the workspace's cost reports, or without costReportIds to every
        report of the workspace, as a deploy pipeline or an incident tool does. The body names exactly one of
        startDate and occurredAt, which dates the note in the workspace's time zone. On the whole workspace,
        endDate keeps the alerts the note covers quiet through that day, which takes the right to manage
        alerts and sight of all the cost it covers. A cost report that is not one of the workspace's answers
        404 naming it. Needs a token with `updateCostReport` on the workspace for every request, and
        `manageCostAlerts` too for an end day on a note without costReportIds, which keeps alerts quiet.

        It sends `POST /v1/notes`.

        Args:
            text: What the note says. At most 1,000 characters, not counting surrounding spaces.
            workspace_id: The workspace to create the note in. Left out, it is the client's `workspace_id`.
            start_date: The day the note is on, on the workspace's calendar, or the first of them when it has
                an `end_date`. A note names exactly one of this and `occurred_at`.
            cost_report_ids: The cost reports the note is on, all of the same workspace. Left out or null, it
                is on the whole workspace, so it shows on every cost report, as a deploy or an incident does.
                From 1 to 10.
            tags: Words to find the note by, kept in lower case. One named twice, whatever its case, is
                refused. Each has 1 to 40 letters, digits or `-_.:/`. At most 10.
            url: An https link to read more, such as the pipeline run. Costnative never opens it. Spaces
                around it are removed. At most 2,048 characters.
            context: Further facts as keys and values, such as a commit or an environment, without spaces
                around them, each key once whatever its case. At most 10.
            occurred_at: When what the note records happened. The note is then on that day in the workspace's
                time zone. A note names exactly one of this and `start_date`.
            filter_: Which cost a note on the whole workspace is about, as CQL such as `costs.provider =
                'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold,
                each naming up to 10 values of the provider, the service, the account, a tag or a virtual tag,
                by `=` or `IN`. Left out, it is about all of the workspace's cost.
            category: What the note is about: `business`, `technical` or `provider`. Left out, it has no
                category.
            end_date: The last day it goes on, itself included, from the note's own day to 90 days after it.
                On the whole workspace it keeps the alerts it covers quiet until then, which takes the right
                to manage alerts (`manageCostAlerts`) and to see all of that cost. Left out, the note is about
                its one day.
            is_resolved: Whether the note is created resolved, so it is not among the open ones and keeps no
                alert quiet. Left out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateNoteRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                text=text,
                start_date=start_date,
                cost_report_ids=cost_report_ids,
                tags=tags,
                url=url,
                context=as_list(context),
                occurred_at=occurred_at,
                filter_=filter_,
                category=category,
                end_date=end_date,
                is_resolved=is_resolved,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        note_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete note.

        Deletes a note, a budget's or cost alert's included; the cost reports it stood on stay. Needs a token
        with `updateCostReport` on the workspace.

        It sends `DELETE /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(note_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        note_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Get note.

        Returns a note of the workspace. One whose every cost report is deleted answers 404. Needs a token
        with `viewCostReports` on the workspace.

        It sends `GET /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(note_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        include_resolved: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        sources: builtins.list[NoteSource | str] | None | Unset = UNSET,
        categories: builtins.list[NoteCategory | str] | None | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Note, NotePage]:
        """List notes.

        Returns the workspace's notes by startDate, earliest first, open ones unless includeResolved is set.
        With costReportId, those on that report and the whole workspace's. search, sources, categories and
        tags narrow the list; each list keeps a note holding any of its values. An unknown costReportId
        answers 404. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/notes`.

        Args:
            workspace_id: The workspace whose notes are listed. Left out, it is the client's `workspace_id`.
            cost_report_id: Only the notes on this cost report and those on the whole workspace.
            start_date: The first day listed, inclusive; a note still running on it is listed too.
            end_date: The last day listed, inclusive.
            include_resolved: Lists resolved notes too; they are left out by default.
            search: Matches a note's text or a budget's or cost alert's name, ignoring case; at most 200
                characters.
            sources: Only notes of these sources; repeat the parameter for several. At most 3 values.
            categories: Only notes of these categories; repeat the parameter for several. At most 3 values.
            tags: Only notes carrying any of these tags; repeat the parameter for several. At most 10 values.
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
                    "costReportId": cost_report_id,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "includeResolved": include_resolved,
                    "search": search,
                    "sources": sources,
                    "categories": categories,
                    "tags": tags,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        note_id: str,
        *,
        start_date: datetime.date | Unset = UNSET,
        text: str | Unset = UNSET,
        cost_report_ids: builtins.list[str] | None | Unset = UNSET,
        tags: builtins.list[str] | Unset = UNSET,
        url: None | str | Unset = UNSET,
        context: Sequence[NoteContextEntry | Mapping[str, Any]] | Unset = UNSET,
        occurred_at: datetime.datetime | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        category: None | NoteCategory | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        is_resolved: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Update note.

        Changes the fields the body names. A field left out keeps its value, and null removes the url,
        occurredAt, filter, category or endDate and puts the note on the whole workspace for costReportIds.
        isResolved resolves the note or reopens it. A budget's or cost alert's note records what fired and
        takes isResolved alone. A note left on the whole workspace with an end day keeps alerts quiet, which
        takes the right to manage alerts and sight of all the cost it covers. Needs a token with
        `updateCostReport` on the workspace for every request, and `manageCostAlerts` too where the note then
        stands on the whole workspace with an end day, which keeps alerts quiet.

        It sends `PATCH /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            start_date: The day the note is on, on the workspace's calendar, or the first of them when it has
                an `end_date`. A day other than that of the `occurred_at` it has removes that time. Refused
                beside a new `occurred_at`. Left out, it stays as it is.
            text: What the note says. Left out, it stays as it is. At most 1,000 characters, not counting
                surrounding spaces.
            cost_report_ids: Replaces the cost reports the note is on, all of the same workspace. Null puts it
                on the whole workspace, so it shows on every cost report. Left out, it stays where it is. From
                1 to 10.
            tags: Replaces the words to find the note by, kept in lower case. One named twice, whatever its
                case, is refused. Each has 1 to 40 letters, digits or `-_.:/`. An empty list removes them all.
                Left out, they stay as they are. At most 10.
            url: An https link to read more, such as the pipeline run. Costnative never opens it. Null removes
                it. Left out, it stays as it is. Spaces around it are removed. At most 2,048 characters.
            context: Replaces the further facts as keys and values, such as a commit or an environment,
                without spaces around them, each key once whatever its case. An empty list removes them all.
                Left out, they stay as they are. At most 10.
            occurred_at: When what the note records happened. The note is then on that day in the workspace's
                time zone. Null removes the time and leaves the day. Refused beside a new `start_date`. Left
                out, it stays as it is unless `start_date` moves the note to another day.
            filter_: Which cost a note on the whole workspace is about, as CQL such as `costs.provider =
                'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold,
                each naming up to 10 values of the provider, the service, the account, a tag or a virtual tag,
                by `=` or `IN`. Null makes it about all of the workspace's cost. Left out, it stays as it is,
                and is removed when `cost_report_ids` names cost reports.
            category: What the note is about: `business`, `technical` or `provider`. Null removes it. Left
                out, it stays as it is.
            end_date: The last day it goes on, itself included, from the note's own day to 90 days after it.
                On the whole workspace it keeps the alerts it covers quiet until then, which takes the right
                to manage alerts (`manageCostAlerts`) and to see all of that cost. Null makes the note about
                its one day. Left out, it stays as it is, and a `start_date` it no longer fits is refused.
            is_resolved: Whether the note is resolved, which hides it from the list of open ones. It is the
                only field that can change on a note of a budget or cost alert. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(note_id,),
            json=UpdateNoteRequest(
                start_date=start_date,
                text=text,
                cost_report_ids=cost_report_ids,
                tags=tags,
                url=url,
                context=as_list(context),
                occurred_at=occurred_at,
                filter_=filter_,
                category=category,
                end_date=end_date,
                is_resolved=is_resolved,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncNotesResource(AsyncResource):
    """The operations of ``client.notes``."""

    async def create(
        self,
        *,
        text: str,
        workspace_id: str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        cost_report_ids: builtins.list[str] | None | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        url: None | str | Unset = UNSET,
        context: Sequence[NoteContextEntry | Mapping[str, Any]] | None | Unset = UNSET,
        occurred_at: datetime.datetime | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        category: None | NoteCategory | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        is_resolved: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Create note.

        Pins a dated note to one to ten of the workspace's cost reports, or without costReportIds to every
        report of the workspace, as a deploy pipeline or an incident tool does. The body names exactly one of
        startDate and occurredAt, which dates the note in the workspace's time zone. On the whole workspace,
        endDate keeps the alerts the note covers quiet through that day, which takes the right to manage
        alerts and sight of all the cost it covers. A cost report that is not one of the workspace's answers
        404 naming it. Needs a token with `updateCostReport` on the workspace for every request, and
        `manageCostAlerts` too for an end day on a note without costReportIds, which keeps alerts quiet.

        It sends `POST /v1/notes`.

        Args:
            text: What the note says. At most 1,000 characters, not counting surrounding spaces.
            workspace_id: The workspace to create the note in. Left out, it is the client's `workspace_id`.
            start_date: The day the note is on, on the workspace's calendar, or the first of them when it has
                an `end_date`. A note names exactly one of this and `occurred_at`.
            cost_report_ids: The cost reports the note is on, all of the same workspace. Left out or null, it
                is on the whole workspace, so it shows on every cost report, as a deploy or an incident does.
                From 1 to 10.
            tags: Words to find the note by, kept in lower case. One named twice, whatever its case, is
                refused. Each has 1 to 40 letters, digits or `-_.:/`. At most 10.
            url: An https link to read more, such as the pipeline run. Costnative never opens it. Spaces
                around it are removed. At most 2,048 characters.
            context: Further facts as keys and values, such as a commit or an environment, without spaces
                around them, each key once whatever its case. At most 10.
            occurred_at: When what the note records happened. The note is then on that day in the workspace's
                time zone. A note names exactly one of this and `start_date`.
            filter_: Which cost a note on the whole workspace is about, as CQL such as `costs.provider =
                'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold,
                each naming up to 10 values of the provider, the service, the account, a tag or a virtual tag,
                by `=` or `IN`. Left out, it is about all of the workspace's cost.
            category: What the note is about: `business`, `technical` or `provider`. Left out, it has no
                category.
            end_date: The last day it goes on, itself included, from the note's own day to 90 days after it.
                On the whole workspace it keeps the alerts it covers quiet until then, which takes the right
                to manage alerts (`manageCostAlerts`) and to see all of that cost. Left out, the note is about
                its one day.
            is_resolved: Whether the note is created resolved, so it is not among the open ones and keeps no
                alert quiet. Left out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateNoteRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                text=text,
                start_date=start_date,
                cost_report_ids=cost_report_ids,
                tags=tags,
                url=url,
                context=as_list(context),
                occurred_at=occurred_at,
                filter_=filter_,
                category=category,
                end_date=end_date,
                is_resolved=is_resolved,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        note_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete note.

        Deletes a note, a budget's or cost alert's included; the cost reports it stood on stay. Needs a token
        with `updateCostReport` on the workspace.

        It sends `DELETE /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(note_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        note_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Get note.

        Returns a note of the workspace. One whose every cost report is deleted answers 404. Needs a token
        with `viewCostReports` on the workspace.

        It sends `GET /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(note_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        include_resolved: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        sources: builtins.list[NoteSource | str] | None | Unset = UNSET,
        categories: builtins.list[NoteCategory | str] | None | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Note, NotePage]:
        """List notes.

        Returns the workspace's notes by startDate, earliest first, open ones unless includeResolved is set.
        With costReportId, those on that report and the whole workspace's. search, sources, categories and
        tags narrow the list; each list keeps a note holding any of its values. An unknown costReportId
        answers 404. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/notes`.

        Args:
            workspace_id: The workspace whose notes are listed. Left out, it is the client's `workspace_id`.
            cost_report_id: Only the notes on this cost report and those on the whole workspace.
            start_date: The first day listed, inclusive; a note still running on it is listed too.
            end_date: The last day listed, inclusive.
            include_resolved: Lists resolved notes too; they are left out by default.
            search: Matches a note's text or a budget's or cost alert's name, ignoring case; at most 200
                characters.
            sources: Only notes of these sources; repeat the parameter for several. At most 3 values.
            categories: Only notes of these categories; repeat the parameter for several. At most 3 values.
            tags: Only notes carrying any of these tags; repeat the parameter for several. At most 10 values.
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
                    "costReportId": cost_report_id,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "includeResolved": include_resolved,
                    "search": search,
                    "sources": sources,
                    "categories": categories,
                    "tags": tags,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        note_id: str,
        *,
        start_date: datetime.date | Unset = UNSET,
        text: str | Unset = UNSET,
        cost_report_ids: builtins.list[str] | None | Unset = UNSET,
        tags: builtins.list[str] | Unset = UNSET,
        url: None | str | Unset = UNSET,
        context: Sequence[NoteContextEntry | Mapping[str, Any]] | Unset = UNSET,
        occurred_at: datetime.datetime | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        category: None | NoteCategory | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        is_resolved: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Note:
        """Update note.

        Changes the fields the body names. A field left out keeps its value, and null removes the url,
        occurredAt, filter, category or endDate and puts the note on the whole workspace for costReportIds.
        isResolved resolves the note or reopens it. A budget's or cost alert's note records what fired and
        takes isResolved alone. A note left on the whole workspace with an end day keeps alerts quiet, which
        takes the right to manage alerts and sight of all the cost it covers. Needs a token with
        `updateCostReport` on the workspace for every request, and `manageCostAlerts` too where the note then
        stands on the whole workspace with an end day, which keeps alerts quiet.

        It sends `PATCH /v1/notes/{noteId}`.

        Args:
            note_id: The note's ID.
            start_date: The day the note is on, on the workspace's calendar, or the first of them when it has
                an `end_date`. A day other than that of the `occurred_at` it has removes that time. Refused
                beside a new `occurred_at`. Left out, it stays as it is.
            text: What the note says. Left out, it stays as it is. At most 1,000 characters, not counting
                surrounding spaces.
            cost_report_ids: Replaces the cost reports the note is on, all of the same workspace. Null puts it
                on the whole workspace, so it shows on every cost report. Left out, it stays where it is. From
                1 to 10.
            tags: Replaces the words to find the note by, kept in lower case. One named twice, whatever its
                case, is refused. Each has 1 to 40 letters, digits or `-_.:/`. An empty list removes them all.
                Left out, they stay as they are. At most 10.
            url: An https link to read more, such as the pipeline run. Costnative never opens it. Null removes
                it. Left out, it stays as it is. Spaces around it are removed. At most 2,048 characters.
            context: Replaces the further facts as keys and values, such as a commit or an environment,
                without spaces around them, each key once whatever its case. An empty list removes them all.
                Left out, they stay as they are. At most 10.
            occurred_at: When what the note records happened. The note is then on that day in the workspace's
                time zone. Null removes the time and leaves the day. Refused beside a new `start_date`. Left
                out, it stays as it is unless `start_date` moves the note to another day.
            filter_: Which cost a note on the whole workspace is about, as CQL such as `costs.provider =
                'aws'` or as the cost filter document. It takes up to 5 conditions, all of which must hold,
                each naming up to 10 values of the provider, the service, the account, a tag or a virtual tag,
                by `=` or `IN`. Null makes it about all of the workspace's cost. Left out, it stays as it is,
                and is removed when `cost_report_ids` names cost reports.
            category: What the note is about: `business`, `technical` or `provider`. Null removes it. Left
                out, it stays as it is.
            end_date: The last day it goes on, itself included, from the note's own day to 90 days after it.
                On the whole workspace it keeps the alerts it covers quiet until then, which takes the right
                to manage alerts (`manageCostAlerts`) and to see all of that cost. Null makes the note about
                its one day. Left out, it stays as it is, and a `start_date` it no longer fits is refused.
            is_resolved: Whether the note is resolved, which hides it from the list of open ones. It is the
                only field that can change on a note of a budget or cost alert. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(note_id,),
            json=UpdateNoteRequest(
                start_date=start_date,
                text=text,
                cost_report_ids=cost_report_ids,
                tags=tags,
                url=url,
                context=as_list(context),
                occurred_at=occurred_at,
                filter_=filter_,
                category=category,
                end_date=end_date,
                is_resolved=is_resolved,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
