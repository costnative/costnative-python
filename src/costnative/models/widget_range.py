from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.comparison_mode import ComparisonMode
from ..models.date_range import DateRange
from ..models.granularity import Granularity

T = TypeVar("T", bound="WidgetRange")


@_attrs_define
class WidgetRange:
    """
    Attributes:
        date_range (DateRange | str | None): The widget's own window as a named range, such as `last30Days`, or `custom`
            for the days of `start_date` and `end_date`. Null when it is the dashboard's.
        start_date (datetime.date | None): The first day of a custom window. Null for a named range.
        end_date (datetime.date | None): The last day of a custom window, itself included. Null for a named range.
        granularity (Granularity | str | None): How the widget's cost is split over time, such as `day` or `month`. Null
            when it is the dashboard's.
        comparison_mode (ComparisonMode | str | None): What the widget compares with: `previousPeriod`, the period
            before, or `samePeriodLastYear`, the same days a year earlier. Null when the report's own comparison holds.
    """

    date_range: DateRange | str | None
    start_date: datetime.date | None
    end_date: datetime.date | None
    granularity: Granularity | str | None
    comparison_mode: ComparisonMode | str | None

    def to_dict(self) -> dict[str, Any]:
        date_range: None | str
        date_range = self.date_range

        start_date: None | str
        if isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        granularity: None | str
        granularity = self.granularity

        comparison_mode: None | str
        comparison_mode = self.comparison_mode

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dateRange": date_range,
                "startDate": start_date,
                "endDate": end_date,
                "granularity": granularity,
                "comparisonMode": comparison_mode,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_date_range(data: object) -> DateRange | str | None:
            if data is None:
                return data
            return cast(DateRange | str | None, data)

        date_range = _parse_date_range(d.pop("dateRange"))

        def _parse_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        start_date = _parse_start_date(d.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(d.pop("endDate"))

        def _parse_granularity(data: object) -> Granularity | str | None:
            if data is None:
                return data
            return cast(Granularity | str | None, data)

        granularity = _parse_granularity(d.pop("granularity"))

        def _parse_comparison_mode(data: object) -> ComparisonMode | str | None:
            if data is None:
                return data
            return cast(ComparisonMode | str | None, data)

        comparison_mode = _parse_comparison_mode(d.pop("comparisonMode"))

        widget_range = cls(
            date_range=date_range,
            start_date=start_date,
            end_date=end_date,
            granularity=granularity,
            comparison_mode=comparison_mode,
        )

        return widget_range
