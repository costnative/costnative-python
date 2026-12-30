from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.report_forecast_point import ReportForecastPoint


T = TypeVar("T", bound="ReportGroupForecast")


@_attrs_define
class ReportGroupForecast:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order.
        series (list[ReportForecastPoint]): One point for each bin, from the first day whose cost is still arriving to
            the last day of the window.
    """

    values: list[str]
    series: list[ReportForecastPoint]

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_forecast_point import ReportForecastPoint

        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportForecastPoint.from_dict(series_item_data)

            series.append(series_item)

        report_group_forecast = cls(
            values=values,
            series=series,
        )

        return report_group_forecast
