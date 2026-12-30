from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.comparison_mode import ComparisonMode

T = TypeVar("T", bound="CostReportComparison")


@_attrs_define
class CostReportComparison:
    """
    Attributes:
        mode (ComparisonMode | str): Which window it is: `previousPeriod`, the period before, `samePeriodLastYear`, the
            same days a year earlier, `custom` for the days of `start_date` and `end_date`, or `none`.
        start_date (datetime.date | None): The first day of a custom comparison. Null for any other mode.
        end_date (datetime.date | None): The last day of a custom comparison, itself included. Null for any other mode.
    """

    mode: ComparisonMode | str
    start_date: datetime.date | None
    end_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "mode": mode,
                "startDate": start_date,
                "endDate": end_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        mode = d.pop("mode")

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

        cost_report_comparison = cls(
            mode=mode,
            start_date=start_date,
            end_date=end_date,
        )

        return cost_report_comparison
