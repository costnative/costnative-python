from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="BusinessMetricValue")


@_attrs_define
class BusinessMetricValue:
    """
    Attributes:
        date (datetime.date): The day the value is for.
        amount (str): The quantity of the day, or of the hour when `hour` names one, in the metric's unit.
        labels (dict[str, str]): The value's labels, by the names in the metric's `labelColumns`. An empty label is left
            out.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null for a figure by the day.
    """

    date: datetime.date
    amount: str
    labels: dict[str, str]
    hour: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        amount = self.amount

        labels = self.labels

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "amount": amount,
                "labels": labels,
                "hour": hour,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        amount = d.pop("amount")

        labels = d.pop("labels")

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

        business_metric_value = cls(
            date=date,
            amount=amount,
            labels=labels,
            hour=hour,
        )

        return business_metric_value
