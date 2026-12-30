from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ForecastMonth")


@_attrs_define
class ForecastMonth:
    """
    Attributes:
        month (str): The month, as `YYYY-MM`.
        forecast_cost (str): The cost expected over the month. For the current month it holds the cost so far.
        lower_bound (str): The low end of the likely range, which holds about four of five outcomes. More than three
            months ahead it is a rough guide.
        upper_bound (str): The high end of the likely range, which holds about four of five outcomes. More than three
            months ahead it is a rough guide.
    """

    month: str
    forecast_cost: str
    lower_bound: str
    upper_bound: str

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        forecast_cost = self.forecast_cost

        lower_bound = self.lower_bound

        upper_bound = self.upper_bound

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "forecastCost": forecast_cost,
                "lowerBound": lower_bound,
                "upperBound": upper_bound,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        month = d.pop("month")

        forecast_cost = d.pop("forecastCost")

        lower_bound = d.pop("lowerBound")

        upper_bound = d.pop("upperBound")

        forecast_month = cls(
            month=month,
            forecast_cost=forecast_cost,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
        )

        return forecast_month
