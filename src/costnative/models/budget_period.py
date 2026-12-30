from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="BudgetPeriod")


@_attrs_define
class BudgetPeriod:
    """
    Attributes:
        start_date (datetime.date): The first day of the period.
        end_date (datetime.date): The last day of the period, itself included.
        amount (str): The budget for the period, in its currency or its usage unit.
    """

    start_date: datetime.date
    end_date: datetime.date
    amount: str

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "endDate": end_date,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        amount = d.pop("amount")

        budget_period = cls(
            start_date=start_date,
            end_date=end_date,
            amount=amount,
        )

        return budget_period
