from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.amplitude_metric_measure import AmplitudeMetricMeasure
from ..models.amplitude_metric_query_type import AmplitudeMetricQueryType

T = TypeVar("T", bound="AmplitudeMetricQuery")


@_attrs_define
class AmplitudeMetricQuery:
    """
    Attributes:
        type_ (AmplitudeMetricQueryType | str): What is counted: `users`, active or new, or `event`, the event named by
            `event`.
        event (None | str): The event's name. Null with the type `users`.
        measure (AmplitudeMetricMeasure | str): What a day's value is: `active` or `new` with `users`, `uniques` or
            `totals` with `event`.
        rolling_days (int | None): How many days back a day's unique users are counted over. Null when only the day
            itself is.
        group_by (list[str]): The property the value is split by. Empty when there is one value a day. At most 1.
    """

    type_: AmplitudeMetricQueryType | str
    event: None | str
    measure: AmplitudeMetricMeasure | str
    rolling_days: int | None
    group_by: list[str]

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        event: None | str
        event = self.event

        measure = self.measure

        rolling_days: int | None
        rolling_days = self.rolling_days

        group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "event": event,
                "measure": measure,
                "rollingDays": rolling_days,
                "groupBy": group_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_event(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        event = _parse_event(d.pop("event"))

        measure = d.pop("measure")

        def _parse_rolling_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rolling_days = _parse_rolling_days(d.pop("rollingDays"))

        group_by = cast(list[str], d.pop("groupBy"))

        amplitude_metric_query = cls(
            type_=type_,
            event=event,
            measure=measure,
            rolling_days=rolling_days,
            group_by=group_by,
        )

        return amplitude_metric_query
