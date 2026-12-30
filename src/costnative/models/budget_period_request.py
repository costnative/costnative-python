from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day, sent_decimal

T = TypeVar("T", bound="BudgetPeriodRequest")


@_attrs_define
class BudgetPeriodRequest:
    """
    Attributes:
        start_date (datetime.date): The first day of the period. The first period starts on the budget's `start_date`,
            each later one on the day after the period before ends, as the budget's cadence has it.
        amount (decimal.Decimal | str): The budget for the period, in its currency or its usage unit. More than 0, below
            10^16 and with at most two decimals.
    """

    start_date: datetime.date
    amount: decimal.Decimal | str

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        amount = sent_decimal("amount", self.amount)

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

        budget_period_request = cls(
            start_date=start_date,
            amount=amount,
        )

        return budget_period_request
