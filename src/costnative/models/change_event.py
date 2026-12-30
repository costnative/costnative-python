from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.change_event_type import ChangeEventType

T = TypeVar("T", bound="ChangeEvent")


@_attrs_define
class ChangeEvent:
    """
    Attributes:
        id (str): The change event's ID. It stays the same each time the event is read again from its source.
        connection_id (str): The connection the change event was read through.
        type_ (ChangeEventType | str): What happened: a `deployment` to production, a `pullRequestMerged` into the
            default branch, a `commitmentStarted` or a `commitmentEnded`.
        subject (str): What it happened to: the repository, as `owner/name`, or the commitment's name, or its ID when it
            has none.
        label (str): The environment of a deployment, the number of a pull request such as `#42`, or the type of a
            commitment, as `GET /v1/commitments` has it, and `commitment` for one of no known type.
        url (None | str): The address of the deployment or pull request. Null for a commitment, which has none.
        occurred_at (datetime.datetime): When it happened. A chart marks it on that UTC day.
    """

    id: str
    connection_id: str
    type_: ChangeEventType | str
    subject: str
    label: str
    url: None | str
    occurred_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        connection_id = self.connection_id

        type_ = self.type_

        subject = self.subject

        label = self.label

        url: None | str
        url = self.url

        occurred_at = sent_instant("occurred_at", self.occurred_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "connectionId": connection_id,
                "type": type_,
                "subject": subject,
                "label": label,
                "url": url,
                "occurredAt": occurred_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        connection_id = d.pop("connectionId")

        type_ = d.pop("type")

        subject = d.pop("subject")

        label = d.pop("label")

        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))

        occurred_at = datetime.datetime.fromisoformat(d.pop("occurredAt"))

        change_event = cls(
            id=id,
            connection_id=connection_id,
            type_=type_,
            subject=subject,
            label=label,
            url=url,
            occurred_at=occurred_at,
        )

        return change_event
