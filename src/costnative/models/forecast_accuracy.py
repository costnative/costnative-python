from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.forecast_accuracy_month import ForecastAccuracyMonth


T = TypeVar("T", bound="ForecastAccuracy")


@_attrs_define
class ForecastAccuracy:
    """
    Attributes:
        average_error_percent (float | None): How far off the forecast was on average, in percent of what the compared
            months cost. Too high and too low do not cancel out. Null with fewer than two compared months.
        compared_month_count (int): How many months the average covers, which are those with a `differencePercent`.
        months (list[ForecastAccuracyMonth]): The past months, the newest first. At most 6.
    """

    average_error_percent: float | None
    compared_month_count: int
    months: list[ForecastAccuracyMonth]

    def to_dict(self) -> dict[str, Any]:
        average_error_percent: float | None
        average_error_percent = self.average_error_percent

        compared_month_count = self.compared_month_count

        months = []
        for months_item_data in self.months:
            months_item = sent_object("months_item_data", months_item_data)

            months.append(months_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "averageErrorPercent": average_error_percent,
                "comparedMonthCount": compared_month_count,
                "months": months,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.forecast_accuracy_month import ForecastAccuracyMonth

        d = dict(src_dict)

        def _parse_average_error_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        average_error_percent = _parse_average_error_percent(
            d.pop("averageErrorPercent")
        )

        compared_month_count = d.pop("comparedMonthCount")

        months = []
        _months = d.pop("months")
        for months_item_data in _months:
            months_item = ForecastAccuracyMonth.from_dict(months_item_data)

            months.append(months_item)

        forecast_accuracy = cls(
            average_error_percent=average_error_percent,
            compared_month_count=compared_month_count,
            months=months,
        )

        return forecast_accuracy
