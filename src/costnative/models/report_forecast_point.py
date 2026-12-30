from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="ReportForecastPoint")


@_attrs_define
class ReportForecastPoint:
    """
    Attributes:
        date (datetime.date): The first day of the bin, as the report's `series` dates it.
        forecast_cost (str): The cost expected in the bin, in `summary.currency`: its cost so far, with each day still
            arriving or to come counted at its forecast where that is higher.
        lower_bound (str): The low end of the bin's likely range.
        upper_bound (str): The high end of the bin's likely range.
    """

    date: datetime.date
    forecast_cost: str
    lower_bound: str
    upper_bound: str

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        forecast_cost = self.forecast_cost

        lower_bound = self.lower_bound

        upper_bound = self.upper_bound

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "forecastCost": forecast_cost,
                "lowerBound": lower_bound,
                "upperBound": upper_bound,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        forecast_cost = d.pop("forecastCost")

        lower_bound = d.pop("lowerBound")

        upper_bound = d.pop("upperBound")

        report_forecast_point = cls(
            date=date,
            forecast_cost=forecast_cost,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
        )

        return report_forecast_point
