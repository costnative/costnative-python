from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.report_forecast_point import ReportForecastPoint
    from ..models.report_forecast_total import ReportForecastTotal


T = TypeVar("T", bound="ReportForecast")


@_attrs_define
class ReportForecast:
    """
    Attributes:
        series (list[ReportForecastPoint]): One point for each bin, from the first day whose cost is still arriving to
            the last day of the window.
        total (ReportForecastTotal): Where the window's cost will land: the cost so far and the forecast for the days
            still to come. Its range is narrower than the ranges of `series` added together.
    """

    series: list[ReportForecastPoint]
    total: ReportForecastTotal

    def to_dict(self) -> dict[str, Any]:
        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        total = sent_object("total", self.total)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "series": series,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_forecast_point import ReportForecastPoint
        from ..models.report_forecast_total import ReportForecastTotal

        d = dict(src_dict)
        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportForecastPoint.from_dict(series_item_data)

            series.append(series_item)

        total = ReportForecastTotal.from_dict(d.pop("total"))

        report_forecast = cls(
            series=series,
            total=total,
        )

        return report_forecast
