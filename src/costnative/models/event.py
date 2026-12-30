from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.event_type import EventType

T = TypeVar("T", bound="Event")


@_attrs_define
class Event:
    """
    Attributes:
        id (str): The event's ID, which every webhook delivery of it carries as `eventId`.
        type_ (EventType | str): What happened, such as `budget_alert`, as a webhook's `type_` names it.
        occurred_at (datetime.datetime): When the event happened, as a webhook's `occurred_at`.
        workspace_id (None | str): The workspace the event happened in. Null for an event of a connection or of the
            organization.
        connection_id (None | str): The connection the event is about. Null for every other event.
        data (dict[str, Any] | None): What the event says, in the fields a webhook's `data` has for its type.
            Costnative's documentation has the JSON Schema of each type, and a new field can be added to any of them. Null
            for an event whose details this API does not give.
    """

    id: str
    type_: EventType | str
    occurred_at: datetime.datetime
    workspace_id: None | str
    connection_id: None | str
    data: dict[str, Any] | None

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        type_ = self.type_

        occurred_at = sent_instant("occurred_at", self.occurred_at)

        workspace_id: None | str
        workspace_id = self.workspace_id

        connection_id: None | str
        connection_id = self.connection_id

        data: dict[str, Any] | None
        data = self.data

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "occurredAt": occurred_at,
                "workspaceId": workspace_id,
                "connectionId": connection_id,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))

        def _parse_workspace_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        workspace_id = _parse_workspace_id(d.pop("workspaceId"))

        def _parse_connection_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connection_id = _parse_connection_id(d.pop("connectionId"))

        def _parse_data(data: object) -> dict[str, Any] | None:
            if data is None:
                return data
            return cast(dict[str, Any] | None, data)

        data = _parse_data(d.pop("data"))

        event = cls(
            id=id,
            type_=type_,
            occurred_at=occurred_at,
            workspace_id=workspace_id,
            connection_id=connection_id,
            data=data,
        )

        return event
