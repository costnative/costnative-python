from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.comparison_mode import ComparisonMode
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWidgetRangeRequest")


@_attrs_define
class UpdateWidgetRangeRequest:
    """
    Attributes:
        date_range (DateRange | str | None | Unset): The widget's own window as a named range, such as `last30Days`, or
            `custom` for the days of `start_date` and `end_date`. Null takes the dashboard's. Left out, it stays as it is.
        start_date (datetime.date | None | Unset): The first day of a custom window. A day is refused while the window
            is not `custom`, and null while it is. Left out, it stays as it is, and a named range drops it.
        end_date (datetime.date | None | Unset): The last day of a custom window, itself included. A day is refused
            while the window is not `custom`, and null while it is. Left out, it stays as it is, and a named range drops it.
        granularity (Granularity | str | None | Unset): How the widget's cost is split over time, such as `day` or
            `month`. `hour` needs a window of at most 31 days within the last 62. Null takes the dashboard's. Left out, it
            stays as it is.
        comparison_mode (ComparisonMode | str | None | Unset): What the widget compares with: `previousPeriod`, the
            period before, or `samePeriodLastYear`, the same days a year earlier. Null takes the report's own comparison.
            Left out, it stays as it is. `none` and `custom` are refused.
    """

    date_range: DateRange | str | None | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    granularity: Granularity | str | None | Unset = UNSET
    comparison_mode: ComparisonMode | str | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_range: None | str | Unset
        if isinstance(self.date_range, Unset):
            date_range = UNSET
        else:
            date_range = self.date_range

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        granularity: None | str | Unset
        if isinstance(self.granularity, Unset):
            granularity = UNSET
        else:
            granularity = self.granularity

        comparison_mode: None | str | Unset
        if isinstance(self.comparison_mode, Unset):
            comparison_mode = UNSET
        else:
            comparison_mode = self.comparison_mode

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_range is not UNSET:
            field_dict["dateRange"] = date_range
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
        if comparison_mode is not UNSET:
            field_dict["comparisonMode"] = comparison_mode

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_date_range(data: object) -> DateRange | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(DateRange | str | None | Unset, data)

        date_range = _parse_date_range(d.pop("dateRange", UNSET))

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        def _parse_granularity(data: object) -> Granularity | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Granularity | str | None | Unset, data)

        granularity = _parse_granularity(d.pop("granularity", UNSET))

        def _parse_comparison_mode(data: object) -> ComparisonMode | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ComparisonMode | str | None | Unset, data)

        comparison_mode = _parse_comparison_mode(d.pop("comparisonMode", UNSET))

        update_widget_range_request = cls(
            date_range=date_range,
            start_date=start_date,
            end_date=end_date,
            granularity=granularity,
            comparison_mode=comparison_mode,
        )

        return update_widget_range_request
