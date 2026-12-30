from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="CostAlertPreviewGroupDay")


@_attrs_define
class CostAlertPreviewGroupDay:
    """
    Attributes:
        value (str): The value of the grouping, as the preview's `groups` name it.
        actual_value (None | str): What was measured for the value up to that day. Null when it could not be measured.
        comparison_value (None | str): What it was compared with. Null when the alert compares with nothing, and when it
            could not be measured.
        is_breached (bool | None): Whether the value crossed the threshold. Null when it could not be measured.
        is_notified (bool): Whether the value crossed the threshold anew that day, so that the day's message would name
            it.
        first_used_date (datetime.date | None): For a value told as new that day, the day its cost began. Null
            otherwise.
    """

    value: str
    actual_value: None | str
    comparison_value: None | str
    is_breached: bool | None
    is_notified: bool
    first_used_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        actual_value: None | str
        actual_value = self.actual_value

        comparison_value: None | str
        comparison_value = self.comparison_value

        is_breached: bool | None
        is_breached = self.is_breached

        is_notified = self.is_notified

        first_used_date: None | str
        if isinstance(self.first_used_date, datetime.date):
            first_used_date = sent_day("first_used_date", self.first_used_date)

        else:
            first_used_date = self.first_used_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "actualValue": actual_value,
                "comparisonValue": comparison_value,
                "isBreached": is_breached,
                "isNotified": is_notified,
                "firstUsedDate": first_used_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value")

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

        def _parse_first_used_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                first_used_date_type_0 = datetime.date.fromisoformat(data)

                return first_used_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        first_used_date = _parse_first_used_date(d.pop("firstUsedDate"))

        cost_alert_preview_group_day = cls(
            value=value,
            actual_value=actual_value,
            comparison_value=comparison_value,
            is_breached=is_breached,
            is_notified=is_notified,
            first_used_date=first_used_date,
        )

        return cost_alert_preview_group_day
