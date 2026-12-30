from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_decimal, sent_instant
from ..types import UNSET, Unset

T = TypeVar("T", bound="BusinessMetricValueRequest")


@_attrs_define
class BusinessMetricValueRequest:
    """
    Attributes:
        date (datetime.date): The day the value is for, from 2000-01-01 to 2100-12-31. Required.
        amount (decimal.Decimal | str): The quantity of the day or hour. Required, 0 or more, below 10^20 and with at
            most 8 decimal places.
        hour (datetime.datetime | None | Unset): The hour the value is for, as the UTC instant it starts at, such as
            `2026-12-01T14:00:00Z`. It is a whole hour and has to fall on `date` in UTC. Required for a metric by the hour,
            refused for one by the day.
        labels (dict[str, str] | None | Unset): The value's labels, by the names in the metric's `labelColumns`. A label
            left out stays empty, null is refused, and spaces around a value are removed. At most 100 characters each.
    """

    date: datetime.date
    amount: decimal.Decimal | str
    hour: datetime.datetime | None | Unset = UNSET
    labels: dict[str, str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        amount = sent_decimal("amount", self.amount)

        hour: None | str | Unset
        if isinstance(self.hour, Unset):
            hour = UNSET
        elif isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        labels: dict[str, str] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        else:
            labels = self.labels

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "amount": amount,
            }
        )
        if hour is not UNSET:
            field_dict["hour"] = hour
        if labels is not UNSET:
            field_dict["labels"] = labels

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        amount = d.pop("amount")

        def _parse_hour(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        hour = _parse_hour(d.pop("hour", UNSET))

        def _parse_labels(data: object) -> dict[str, str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(dict[str, str] | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        business_metric_value_request = cls(
            date=date,
            amount=amount,
            hour=hour,
            labels=labels,
        )

        return business_metric_value_request
