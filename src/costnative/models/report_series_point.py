from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.report_group import ReportGroup


T = TypeVar("T", bound="ReportSeriesPoint")


@_attrs_define
class ReportSeriesPoint:
    """
    Attributes:
        date (datetime.date): The first day of the bin.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null unless the report is by the
            hour.
        groups (list[ReportGroup]): The largest groups in the bin and the remainder. One item without values for a
            report with no grouping.
    """

    date: datetime.date
    hour: datetime.datetime | None
    groups: list[ReportGroup]

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        groups = []
        for groups_item_data in self.groups:
            groups_item = sent_object("groups_item_data", groups_item_data)

            groups.append(groups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "hour": hour,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_group import ReportGroup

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

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = ReportGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        report_series_point = cls(
            date=date,
            hour=hour,
            groups=groups,
        )

        return report_series_point
