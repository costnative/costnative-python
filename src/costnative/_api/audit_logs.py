"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource
from .._values import sent_instant
from ..models.audit_log_actor_type import AuditLogActorType
from ..models.audit_log_entry import AuditLogEntry
from ..models.audit_log_entry_page import AuditLogEntryPage
from ..models.audit_log_event_name import AuditLogEventName
from ..models.audit_log_object_type import AuditLogObjectType
from ..types import UNSET, Unset

_LIST: Operation[AuditLogEntryPage] = Operation(
    "audit_logs.list",
    "GET",
    "/v1/audit-logs",
    {200: AuditLogEntryPage.from_dict},
    largest_page=100,
)


class AuditLogsResource(Resource):
    """The operations of ``client.audit_logs``."""

    def list(
        self,
        *,
        event_names: builtins.list[AuditLogEventName | str] | None | Unset = UNSET,
        object_types: builtins.list[AuditLogObjectType | str] | None | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        actor_user_id: None | str | Unset = UNSET,
        actor_types: builtins.list[AuditLogActorType | str] | None | Unset = UNSET,
        target_user_id: None | str | Unset = UNSET,
        from_: datetime.datetime | None | Unset = UNSET,
        to: datetime.datetime | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[AuditLogEntry, AuditLogEntryPage]:
        """List audit log.

        Returns the organization's audit log, newest first: what members, API tokens and the system changed.
        Needs an organization token with `viewAuditLog`.

        It sends `GET /v1/audit-logs`.

        Args:
            event_names: Only the entries of these events, such as `budget.updated`. Repeat the parameter for
                several. Left out, those of every event. At most 277 values.
            object_types: Only the entries about these kinds of object, such as `budget`. Repeat the parameter
                for several. Left out, those about every kind. At most 39 values.
            object_id: Only what was done to this object, by its ID, such as a budget's; one that is not the
                organization's matches nothing.
            actor_user_id: Only what this member did; a user who is not a member matches nothing.
            actor_types: Only what these kinds of actor did. Repeat the parameter for several. An entry
                recorded before its actor's kind was stored matches none but partner, when a partner's manager
                acted.
            target_user_id: Only what was done to this member.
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
                    "eventNames": event_names,
                    "objectTypes": object_types,
                    "objectId": object_id,
                    "actorUserId": actor_user_id,
                    "actorTypes": actor_types,
                    "targetUserId": target_user_id,
                    "from": sent_instant("from_", from_),
                    "to": sent_instant("to", to),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncAuditLogsResource(AsyncResource):
    """The operations of ``client.audit_logs``."""

    def list(
        self,
        *,
        event_names: builtins.list[AuditLogEventName | str] | None | Unset = UNSET,
        object_types: builtins.list[AuditLogObjectType | str] | None | Unset = UNSET,
        object_id: None | str | Unset = UNSET,
        actor_user_id: None | str | Unset = UNSET,
        actor_types: builtins.list[AuditLogActorType | str] | None | Unset = UNSET,
        target_user_id: None | str | Unset = UNSET,
        from_: datetime.datetime | None | Unset = UNSET,
        to: datetime.datetime | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[AuditLogEntry, AuditLogEntryPage]:
        """List audit log.

        Returns the organization's audit log, newest first: what members, API tokens and the system changed.
        Needs an organization token with `viewAuditLog`.

        It sends `GET /v1/audit-logs`.

        Args:
            event_names: Only the entries of these events, such as `budget.updated`. Repeat the parameter for
                several. Left out, those of every event. At most 277 values.
            object_types: Only the entries about these kinds of object, such as `budget`. Repeat the parameter
                for several. Left out, those about every kind. At most 39 values.
            object_id: Only what was done to this object, by its ID, such as a budget's; one that is not the
                organization's matches nothing.
            actor_user_id: Only what this member did; a user who is not a member matches nothing.
            actor_types: Only what these kinds of actor did. Repeat the parameter for several. An entry
                recorded before its actor's kind was stored matches none but partner, when a partner's manager
                acted.
            target_user_id: Only what was done to this member.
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
                    "eventNames": event_names,
                    "objectTypes": object_types,
                    "objectId": object_id,
                    "actorUserId": actor_user_id,
                    "actorTypes": actor_types,
                    "targetUserId": target_user_id,
                    "from": sent_instant("from_", from_),
                    "to": sent_instant("to", to),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
