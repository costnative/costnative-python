from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.audit_log_actor_type import AuditLogActorType
from ..models.audit_log_event_name import AuditLogEventName
from ..models.audit_log_object_type import AuditLogObjectType

T = TypeVar("T", bound="AuditLogEntry")


@_attrs_define
class AuditLogEntry:
    """
    Attributes:
        id (str): The entry's ID.
        event_name (AuditLogEventName | str): What happened, such as `team.created` or `budget.updated`.
        object_type (AuditLogObjectType | str | None): The kind of object that changed, such as `budget`. `before` and
            `after` then hold the object. Null when the event is about no such object.
        object_id (None | str): The ID of the object, as `object_id` takes it to list all that was done to it. Null when
            the event is about no such object, when its kind has no ID, and when the object was erased for good. A deleted
            object keeps its ID here.
        actor_user_id (None | str): The member who acted. Null when it was no member, such as an API token, and when the
            account no longer exists.
        actor_name (None | str): The name of who acted. Null when it is not known.
        actor_type (AuditLogActorType | str | None): Who acted: a `member`, an `apiToken`, which an app signed in for a
            member counts as, a `partner`'s manager, `costnative` itself, the `system` or someone `anonymous`. Null on old
            entries that did not record it.
        api_token_name (None | str): The name of the API token, or of the app, that acted. Null unless `actor_type` is
            `apiToken`.
        target_user_id (None | str): The member the event was about, such as one whose role changed. Null when it was
            about no member.
        managed_by_partner_name (None | str): The name of the partner whose manager acted. Who it was, and from where,
            is left out. Null when no partner's manager did.
        managed_organization_name (None | str): On a partner's own audit log, the name of the organization it manages in
            which one of its staff acted. Null for every other entry.
        ip_address (None | str): The IP address the request came from. Null when none was recorded.
        user_agent (None | str): The browser or program that sent the request, as it names itself. Null when none was
            recorded.
        before (dict[str, Any] | None): The object before the change. Its fields differ by the kind of object, are for a
            person to read, and more can be added. Null when the event created the object, and when it is about none.
        after (dict[str, Any] | None): The object after the change, in fields as `before` has them. Null when the event
            deleted the object, and when it is about none.
        details (dict[str, Any] | None): What else the event recorded, such as why a sign-in failed. Its fields differ
            from event to event, are for a person to read, and more can be added. Null when there is nothing else.
        occurred_at (datetime.datetime): When it happened.
    """

    id: str
    event_name: AuditLogEventName | str
    object_type: AuditLogObjectType | str | None
    object_id: None | str
    actor_user_id: None | str
    actor_name: None | str
    actor_type: AuditLogActorType | str | None
    api_token_name: None | str
    target_user_id: None | str
    managed_by_partner_name: None | str
    managed_organization_name: None | str
    ip_address: None | str
    user_agent: None | str
    before: dict[str, Any] | None
    after: dict[str, Any] | None
    details: dict[str, Any] | None
    occurred_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        event_name = self.event_name

        object_type: None | str
        object_type = self.object_type

        object_id: None | str
        object_id = self.object_id

        actor_user_id: None | str
        actor_user_id = self.actor_user_id

        actor_name: None | str
        actor_name = self.actor_name

        actor_type: None | str
        actor_type = self.actor_type

        api_token_name: None | str
        api_token_name = self.api_token_name

        target_user_id: None | str
        target_user_id = self.target_user_id

        managed_by_partner_name: None | str
        managed_by_partner_name = self.managed_by_partner_name

        managed_organization_name: None | str
        managed_organization_name = self.managed_organization_name

        ip_address: None | str
        ip_address = self.ip_address

        user_agent: None | str
        user_agent = self.user_agent

        before: dict[str, Any] | None
        before = self.before

        after: dict[str, Any] | None
        after = self.after

        details: dict[str, Any] | None
        details = self.details

        occurred_at = sent_instant("occurred_at", self.occurred_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "eventName": event_name,
                "objectType": object_type,
                "objectId": object_id,
                "actorUserId": actor_user_id,
                "actorName": actor_name,
                "actorType": actor_type,
                "apiTokenName": api_token_name,
                "targetUserId": target_user_id,
                "managedByPartnerName": managed_by_partner_name,
                "managedOrganizationName": managed_organization_name,
                "ipAddress": ip_address,
                "userAgent": user_agent,
                "before": before,
                "after": after,
                "details": details,
                "occurredAt": occurred_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        event_name = d.pop("eventName")

        def _parse_object_type(data: object) -> AuditLogObjectType | str | None:
            if data is None:
                return data
            return cast(AuditLogObjectType | str | None, data)

        object_type = _parse_object_type(d.pop("objectType"))

        def _parse_object_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        object_id = _parse_object_id(d.pop("objectId"))

        def _parse_actor_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_user_id = _parse_actor_user_id(d.pop("actorUserId"))

        def _parse_actor_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actor_name = _parse_actor_name(d.pop("actorName"))

        def _parse_actor_type(data: object) -> AuditLogActorType | str | None:
            if data is None:
                return data
            return cast(AuditLogActorType | str | None, data)

        actor_type = _parse_actor_type(d.pop("actorType"))

        def _parse_api_token_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        api_token_name = _parse_api_token_name(d.pop("apiTokenName"))

        def _parse_target_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_user_id = _parse_target_user_id(d.pop("targetUserId"))

        def _parse_managed_by_partner_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        managed_by_partner_name = _parse_managed_by_partner_name(
            d.pop("managedByPartnerName")
        )

        def _parse_managed_organization_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        managed_organization_name = _parse_managed_organization_name(
            d.pop("managedOrganizationName")
        )

        def _parse_ip_address(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        ip_address = _parse_ip_address(d.pop("ipAddress"))

        def _parse_user_agent(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        user_agent = _parse_user_agent(d.pop("userAgent"))

        def _parse_before(data: object) -> dict[str, Any] | None:
            if data is None:
                return data
            return cast(dict[str, Any] | None, data)

        before = _parse_before(d.pop("before"))

        def _parse_after(data: object) -> dict[str, Any] | None:
            if data is None:
                return data
            return cast(dict[str, Any] | None, data)

        after = _parse_after(d.pop("after"))

        def _parse_details(data: object) -> dict[str, Any] | None:
            if data is None:
                return data
            return cast(dict[str, Any] | None, data)

        details = _parse_details(d.pop("details"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))

        audit_log_entry = cls(
            id=id,
            event_name=event_name,
            object_type=object_type,
            object_id=object_id,
            actor_user_id=actor_user_id,
            actor_name=actor_name,
            actor_type=actor_type,
            api_token_name=api_token_name,
            target_user_id=target_user_id,
            managed_by_partner_name=managed_by_partner_name,
            managed_organization_name=managed_organization_name,
            ip_address=ip_address,
            user_agent=user_agent,
            before=before,
            after=after,
            details=details,
            occurred_at=occurred_at,
        )

        return audit_log_entry
