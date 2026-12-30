from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.amplitude_metric_measure import AmplitudeMetricMeasure
from ..models.amplitude_metric_query_type import AmplitudeMetricQueryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="AmplitudeMetricQueryRequest")


@_attrs_define
class AmplitudeMetricQueryRequest:
    """
    Attributes:
        type_ (AmplitudeMetricQueryType | str): What is counted: `users`, active or new, or `event`, the event named by
            `event`.
        measure (AmplitudeMetricMeasure | str): What a day's value is: `active` or `new` with `users`, `uniques` or
            `totals` with `event`.
        event (None | str | Unset): The event's name. Required with the type `event`, refused with `users`.
        rolling_days (int | None | Unset): How many days back a day's unique users are counted over: `7` or `30`, only
            with the measure `uniques`. Left out, only the day itself is counted.
        group_by (list[str] | None | Unset): The property the value is split by, one of Amplitude's own or `gp:` and a
            custom user property. Left out, there is one value a day. At most 1.
    """

    type_: AmplitudeMetricQueryType | str
    measure: AmplitudeMetricMeasure | str
    event: None | str | Unset = UNSET
    rolling_days: int | None | Unset = UNSET
    group_by: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        measure = self.measure

        event: None | str | Unset
        if isinstance(self.event, Unset):
            event = UNSET
        else:
            event = self.event

        rolling_days: int | None | Unset
        if isinstance(self.rolling_days, Unset):
            rolling_days = UNSET
        else:
            rolling_days = self.rolling_days

        group_by: list[str] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "measure": measure,
            }
        )
        if event is not UNSET:
            field_dict["event"] = event
        if rolling_days is not UNSET:
            field_dict["rollingDays"] = rolling_days
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        measure = d.pop("measure")

        def _parse_event(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        event = _parse_event(d.pop("event", UNSET))

        def _parse_rolling_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rolling_days = _parse_rolling_days(d.pop("rollingDays", UNSET))

        def _parse_group_by(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = cast(list[str], data)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        amplitude_metric_query_request = cls(
            type_=type_,
            measure=measure,
            event=event,
            rolling_days=rolling_days,
            group_by=group_by,
        )

        return amplitude_metric_query_request
