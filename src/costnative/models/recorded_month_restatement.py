from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_instant

T = TypeVar("T", bound="RecordedMonthRestatement")


@_attrs_define
class RecordedMonthRestatement:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        restated_at (datetime.datetime): When the provider's latest restatement of the month arrived.
    """

    connection_id: str
    connection_name: str
    restated_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        connection_name = self.connection_name

        restated_at = sent_instant("restated_at", self.restated_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "restatedAt": restated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        restated_at = datetime.datetime.fromisoformat(d.pop("restatedAt"))

        recorded_month_restatement = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            restated_at=restated_at,
        )

        return recorded_month_restatement
