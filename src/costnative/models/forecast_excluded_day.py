from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="ForecastExcludedDay")


@_attrs_define
class ForecastExcludedDay:
    """
    Attributes:
        date (datetime.date): The day.
        amount (str): What the day cost beyond its expected cost, in the same currency as the forecast. Negative for a
            refund.
    """

    date: datetime.date
    amount: str

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        amount = d.pop("amount")

        forecast_excluded_day = cls(
            date=date,
            amount=amount,
        )

        return forecast_excluded_day
