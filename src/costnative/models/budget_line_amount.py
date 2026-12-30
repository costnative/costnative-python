from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="BudgetLineAmount")


@_attrs_define
class BudgetLineAmount:
    """
    Attributes:
        start_date (datetime.date): The first day of the period the amount is for.
        amount (str): The line's amount for the period, in the budget's currency.
    """

    start_date: datetime.date
    amount: str

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        amount = d.pop("amount")

        budget_line_amount = cls(
            start_date=start_date,
            amount=amount,
        )

        return budget_line_amount
