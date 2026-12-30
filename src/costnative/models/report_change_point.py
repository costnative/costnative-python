from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="ReportChangePoint")


@_attrs_define
class ReportChangePoint:
    """
    Attributes:
        date (datetime.date): The first bin of the new level, as `series` dates it.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null unless the report is by the
            hour.
        before (str): The average of the bins before the change, back to the change point before it or the start of the
            window.
        after (str): The average of the bins from the change on, up to the next change point or the end of the window.
        change_percent (float | None): The change in percent of `before`. Null when `before` is zero.
    """

    date: datetime.date
    hour: datetime.datetime | None
    before: str
    after: str
    change_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        before = self.before

        after = self.after

        change_percent: float | None
        change_percent = self.change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "hour": hour,
                "before": before,
                "after": after,
                "changePercent": change_percent,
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

        before = d.pop("before")

        after = d.pop("after")

        def _parse_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_percent = _parse_change_percent(d.pop("changePercent"))

        report_change_point = cls(
            date=date,
            hour=hour,
            before=before,
            after=after,
            change_percent=change_percent,
        )

        return report_change_point
