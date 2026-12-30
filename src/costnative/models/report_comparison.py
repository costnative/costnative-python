from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.comparison_mode import ComparisonMode

if TYPE_CHECKING:
    from ..models.report_comparison_point import ReportComparisonPoint


T = TypeVar("T", bound="ReportComparison")


@_attrs_define
class ReportComparison:
    """
    Attributes:
        mode (ComparisonMode | str): Which window it is: `previousPeriod`, the period before, `samePeriodLastYear`, the
            same days a year earlier, or `custom` for the report's own days. A report that compares with `none` has no
            comparison here.
        start_date (datetime.date): The first day of the window compared with.
        end_date (datetime.date): The last day of the window compared with, itself included.
        series (list[ReportComparisonPoint]): The figure of the window compared with, one point for each of its bins
            that has one, beside the report's bin. Empty when the bins of that window cannot be compared, though its total
            is.
    """

    mode: ComparisonMode | str
    start_date: datetime.date
    end_date: datetime.date
    series: list[ReportComparisonPoint]

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
                "startDate": start_date,
                "endDate": end_date,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_comparison_point import ReportComparisonPoint

        d = dict(src_dict)
        mode = d.pop("mode")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportComparisonPoint.from_dict(series_item_data)

            series.append(series_item)

        report_comparison = cls(
            mode=mode,
            start_date=start_date,
            end_date=end_date,
            series=series,
        )

        return report_comparison
