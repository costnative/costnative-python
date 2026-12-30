from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.report_month_end_group import ReportMonthEndGroup


T = TypeVar("T", bound="ReportMonthEndForecast")


@_attrs_define
class ReportMonthEndForecast:
    """
    Attributes:
        month_end_date (datetime.date): The last day of the current month, which the forecast runs to.
        groups (list[ReportMonthEndGroup]): The report's largest groups, the largest first. One with no cost in the last
            12 weeks is left out. At most 8.
    """

    month_end_date: datetime.date
    groups: list[ReportMonthEndGroup]

    def to_dict(self) -> dict[str, Any]:
        month_end_date = sent_day("month_end_date", self.month_end_date)

        groups = []
        for groups_item_data in self.groups:
            groups_item = sent_object("groups_item_data", groups_item_data)

            groups.append(groups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthEndDate": month_end_date,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_month_end_group import ReportMonthEndGroup

        d = dict(src_dict)
        month_end_date = datetime.date.fromisoformat(d.pop("monthEndDate"))

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = ReportMonthEndGroup.from_dict(groups_item_data)

            groups.append(groups_item)

        report_month_end_forecast = cls(
            month_end_date=month_end_date,
            groups=groups,
        )

        return report_month_end_forecast
