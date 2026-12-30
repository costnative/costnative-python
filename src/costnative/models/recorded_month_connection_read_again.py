from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="RecordedMonthConnectionReadAgain")


@_attrs_define
class RecordedMonthConnectionReadAgain:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        read_again_through_date (datetime.date): The last day on which the connection reads the month again.
    """

    connection_id: str
    connection_name: str
    read_again_through_date: datetime.date

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        connection_name = self.connection_name

        read_again_through_date = sent_day(
            "read_again_through_date", self.read_again_through_date
        )

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "readAgainThroughDate": read_again_through_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        read_again_through_date = datetime.date.fromisoformat(
            d.pop("readAgainThroughDate")
        )

        recorded_month_connection_read_again = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            read_again_through_date=read_again_through_date,
        )

        return recorded_month_connection_read_again
