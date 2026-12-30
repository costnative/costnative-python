from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.cost_alert_preview_group_day import CostAlertPreviewGroupDay


T = TypeVar("T", bound="CostAlertPreviewDay")


@_attrs_define
class CostAlertPreviewDay:
    """
    Attributes:
        date (datetime.date): The last day measured, and the day the check stands for.
        actual_value (None | str): What was measured up to that day. For an alert with a grouping, it is the value the
            message would name first. Null when it could not be measured.
        comparison_value (None | str): What it was compared with. Null when the alert compares with nothing, and when it
            could not be measured.
        is_breached (bool | None): Whether the threshold was crossed, by any value of a grouping. Null when the day
            could not be measured.
        is_notified (bool): Whether the threshold was crossed anew, so that the alert would have been sent.
        is_suppressed (bool): Whether the threshold was still crossed from a day before, so that nothing would have been
            sent.
        groups (list[CostAlertPreviewGroupDay]): The day for each value of the grouping, in the order of the preview's
            `groups`. Empty when the alert checks one figure.
    """

    date: datetime.date
    actual_value: None | str
    comparison_value: None | str
    is_breached: bool | None
    is_notified: bool
    is_suppressed: bool
    groups: list[CostAlertPreviewGroupDay]

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        actual_value: None | str
        actual_value = self.actual_value

        comparison_value: None | str
        comparison_value = self.comparison_value

        is_breached: bool | None
        is_breached = self.is_breached

        is_notified = self.is_notified

        is_suppressed = self.is_suppressed

        groups = []
        for groups_item_data in self.groups:
            groups_item = sent_object("groups_item_data", groups_item_data)

            groups.append(groups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "actualValue": actual_value,
                "comparisonValue": comparison_value,
                "isBreached": is_breached,
                "isNotified": is_notified,
                "isSuppressed": is_suppressed,
                "groups": groups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_alert_preview_group_day import CostAlertPreviewGroupDay

        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        def _parse_actual_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actual_value = _parse_actual_value(d.pop("actualValue"))

        def _parse_comparison_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        comparison_value = _parse_comparison_value(d.pop("comparisonValue"))

        def _parse_is_breached(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_breached = _parse_is_breached(d.pop("isBreached"))

        is_notified = d.pop("isNotified")

        is_suppressed = d.pop("isSuppressed")

        groups = []
        _groups = d.pop("groups")
        for groups_item_data in _groups:
            groups_item = CostAlertPreviewGroupDay.from_dict(groups_item_data)

            groups.append(groups_item)

        cost_alert_preview_day = cls(
            date=date,
            actual_value=actual_value,
            comparison_value=comparison_value,
            is_breached=is_breached,
            is_notified=is_notified,
            is_suppressed=is_suppressed,
            groups=groups,
        )

        return cost_alert_preview_day
