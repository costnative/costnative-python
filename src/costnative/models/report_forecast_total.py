from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.forecast_excluded_day import ForecastExcludedDay


T = TypeVar("T", bound="ReportForecastTotal")


@_attrs_define
class ReportForecastTotal:
    """
    Attributes:
        forecast_cost (str): The cost expected over the whole window, in `summary.currency`.
        lower_bound (str): The low end of the likely range.
        upper_bound (str): The high end of the likely range.
        excluded_days (list[ForecastExcludedDay]): The days of unusual cost that count in the cost so far but not in the
            forecast for the days to come, newest first. At most 3.
    """

    forecast_cost: str
    lower_bound: str
    upper_bound: str
    excluded_days: list[ForecastExcludedDay]

    def to_dict(self) -> dict[str, Any]:
        forecast_cost = self.forecast_cost

        lower_bound = self.lower_bound

        upper_bound = self.upper_bound

        excluded_days = []
        for excluded_days_item_data in self.excluded_days:
            excluded_days_item = sent_object(
                "excluded_days_item_data", excluded_days_item_data
            )

            excluded_days.append(excluded_days_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "forecastCost": forecast_cost,
                "lowerBound": lower_bound,
                "upperBound": upper_bound,
                "excludedDays": excluded_days,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.forecast_excluded_day import ForecastExcludedDay

        d = dict(src_dict)
        forecast_cost = d.pop("forecastCost")

        lower_bound = d.pop("lowerBound")

        upper_bound = d.pop("upperBound")

        excluded_days = []
        _excluded_days = d.pop("excludedDays")
        for excluded_days_item_data in _excluded_days:
            excluded_days_item = ForecastExcludedDay.from_dict(excluded_days_item_data)

            excluded_days.append(excluded_days_item)

        report_forecast_total = cls(
            forecast_cost=forecast_cost,
            lower_bound=lower_bound,
            upper_bound=upper_bound,
            excluded_days=excluded_days,
        )

        return report_forecast_total
