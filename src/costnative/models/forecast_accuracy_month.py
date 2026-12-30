from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ForecastAccuracyMonth")


@_attrs_define
class ForecastAccuracyMonth:
    """
    Attributes:
        month (str): The month, as `YYYY-MM`.
        forecast_cost (str): The month's cost as forecast on its 15th.
        actual_cost (str): What the month cost, by today's data.
        difference_percent (float | None): The forecast less the actual cost, in percent of the actual cost. Positive
            when the forecast was too high. Null when the month's cost is not above zero.
    """

    month: str
    forecast_cost: str
    actual_cost: str
    difference_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        forecast_cost = self.forecast_cost

        actual_cost = self.actual_cost

        difference_percent: float | None
        difference_percent = self.difference_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "forecastCost": forecast_cost,
                "actualCost": actual_cost,
                "differencePercent": difference_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        month = d.pop("month")

        forecast_cost = d.pop("forecastCost")

        actual_cost = d.pop("actualCost")

        def _parse_difference_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        difference_percent = _parse_difference_percent(d.pop("differencePercent"))

        forecast_accuracy_month = cls(
            month=month,
            forecast_cost=forecast_cost,
            actual_cost=actual_cost,
            difference_percent=difference_percent,
        )

        return forecast_accuracy_month
