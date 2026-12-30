from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.tsuga_metric_aggregate import TsugaMetricAggregate
from ..models.tsuga_metric_signal import TsugaMetricSignal
from ..models.tsuga_metric_time_aggregate import TsugaMetricTimeAggregate

T = TypeVar("T", bound="TsugaMetricQuery")


@_attrs_define
class TsugaMetricQuery:
    """
    Attributes:
        signal (TsugaMetricSignal | str): What is read: `metrics`, `logs` or `traces`.
        aggregate (TsugaMetricAggregate | str): How a day is put together: `count`, `uniqueCount`, `sum`, `average`,
            `min`, `max` or `percentile`.
        field (None | str): The metric or the field that is read. Null when none is.
        percentile (int | None): The percentile. Null for any aggregate but `percentile`.
        time_aggregate (None | TsugaMetricTimeAggregate | str): How a metric's points are put together over time. Null
            when it is not set.
        filter_ (str): What the points must match, in Tsuga's syntax. Empty when nothing is filtered.
        group_by (list[str]): The field the value is split by. Empty when there is one value a day. At most 1.
        label (None | str): The label the groups fill. Null without a `group_by`.
    """

    signal: TsugaMetricSignal | str
    aggregate: TsugaMetricAggregate | str
    field: None | str
    percentile: int | None
    time_aggregate: None | TsugaMetricTimeAggregate | str
    filter_: str
    group_by: list[str]
    label: None | str

    def to_dict(self) -> dict[str, Any]:
        signal = self.signal

        aggregate = self.aggregate

        field: None | str
        field = self.field

        percentile: int | None
        percentile = self.percentile

        time_aggregate: None | str
        time_aggregate = self.time_aggregate

        filter_ = self.filter_

        group_by = self.group_by

        label: None | str
        label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "signal": signal,
                "aggregate": aggregate,
                "field": field,
                "percentile": percentile,
                "timeAggregate": time_aggregate,
                "filter": filter_,
                "groupBy": group_by,
                "label": label,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        signal = d.pop("signal")

        aggregate = d.pop("aggregate")

        def _parse_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        field = _parse_field(d.pop("field"))

        def _parse_percentile(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        percentile = _parse_percentile(d.pop("percentile"))

        def _parse_time_aggregate(
            data: object,
        ) -> None | TsugaMetricTimeAggregate | str:
            if data is None:
                return data
            return cast(None | TsugaMetricTimeAggregate | str, data)

        time_aggregate = _parse_time_aggregate(d.pop("timeAggregate"))

        filter_ = d.pop("filter")

        group_by = cast(list[str], d.pop("groupBy"))

        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))

        tsuga_metric_query = cls(
            signal=signal,
            aggregate=aggregate,
            field=field,
            percentile=percentile,
            time_aggregate=time_aggregate,
            filter_=filter_,
            group_by=group_by,
            label=label,
        )

        return tsuga_metric_query
