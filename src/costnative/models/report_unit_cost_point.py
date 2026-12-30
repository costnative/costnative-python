from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="ReportUnitCostPoint")


@_attrs_define
class ReportUnitCostPoint:
    """
    Attributes:
        date (datetime.date): The first day of the bin, as the report's `series` dates it.
        metric_amount (None | str): The business metric's amount in the bin. Null when it has none.
        value (None | str): The bin's figure, as `method` says: a cost or usage per `scale` units, a gross margin in
            percent, or the metric's amount. Null when the bin has none, and for a gross margin when the metric's unit is
            not the currency of the report's cost.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null unless the report is by the
            hour.
    """

    date: datetime.date
    metric_amount: None | str
    value: None | str
    hour: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        metric_amount: None | str
        metric_amount = self.metric_amount

        value: None | str
        value = self.value

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "metricAmount": metric_amount,
                "value": value,
                "hour": hour,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        def _parse_metric_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        metric_amount = _parse_metric_amount(d.pop("metricAmount"))

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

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

        report_unit_cost_point = cls(
            date=date,
            metric_amount=metric_amount,
            value=value,
            hour=hour,
        )

        return report_unit_cost_point
