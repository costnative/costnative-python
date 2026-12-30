from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="NextDelivery")


@_attrs_define
class NextDelivery:
    """
    Attributes:
        start_date (datetime.date): The first day the delivery covers.
        end_date (datetime.date): The last day the delivery covers, itself included.
        due_date (datetime.date): The day the delivery is due.
    """

    start_date: datetime.date
    end_date: datetime.date
    due_date: datetime.date

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        due_date = sent_day("due_date", self.due_date)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "endDate": end_date,
                "dueDate": due_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        due_date = datetime.date.fromisoformat(d.pop("dueDate"))

        next_delivery = cls(
            start_date=start_date,
            end_date=end_date,
            due_date=due_date,
        )

        return next_delivery
