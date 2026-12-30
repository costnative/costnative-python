from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="ReportFormulaPoint")


@_attrs_define
class ReportFormulaPoint:
    """
    Attributes:
        date (datetime.date): The first day of the bin, as the report's `series` dates it.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null unless the report is by the
            hour.
        value (None | str): The figure in the bin. Null when it has none.
    """

    date: datetime.date
    hour: datetime.datetime | None
    value: None | str

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        value: None | str
        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "hour": hour,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        def _parse_hour(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        hour = _parse_hour(d.pop("hour"))

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        report_formula_point = cls(
            date=date,
            hour=hour,
            value=value,
        )

        return report_formula_point
