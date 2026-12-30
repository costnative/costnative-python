from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportMonthEndGroup")


@_attrs_define
class ReportMonthEndGroup:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order.
        forecast_cost (str): The group's cost expected over the whole month, in `summary.currency`: the cost so far and
            the forecast for the days still to come.
        lower_bound (str): The low end of the likely range, which holds about four of five outcomes.
        upper_bound (str): The high end of the likely range, which holds about four of five outcomes.
    """

    values: list[str]
    forecast_cost: str
    lower_bound: str
    upper_bound: str

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        forecast_cost = self.forecast_cost

        lower_bound = self.lower_bound

        upper_bound = self.upper_bound

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "forecastCost": forecast_cost,
                "lowerBound": lower_bound,
                "upperBound": upper_bound,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        forecast_cost = d.pop("forecastCost")

        lower_bound = d.pop("lowerBound")

        upper_bound = d.pop("upperBound")

        report_month_end_group = cls(
            values=values,
            forecast_cost=forecast_cost,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
        )

        return report_month_end_group
