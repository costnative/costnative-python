from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.tsuga_metric_aggregate import TsugaMetricAggregate
from ..models.tsuga_metric_signal import TsugaMetricSignal
from ..models.tsuga_metric_time_aggregate import TsugaMetricTimeAggregate
from ..types import UNSET, Unset

T = TypeVar("T", bound="TsugaMetricQueryRequest")


@_attrs_define
class TsugaMetricQueryRequest:
    """
    Attributes:
        signal (TsugaMetricSignal | str): What is read: `metrics`, `logs` or `traces`.
        aggregate (TsugaMetricAggregate | str): How a day is put together: `count`, `uniqueCount`, `sum`, `average`,
            `min`, `max` or `percentile`.
        field (None | str | Unset): The metric or the field that is read. Required, but refused for a `count` of logs or
            traces.
        percentile (int | None | Unset): The percentile: `50`, `95` or `99`. Required for the aggregate `percentile`,
            refused for any other.
        time_aggregate (None | TsugaMetricTimeAggregate | str | Unset): How a metric's points are put together over
            time: `avg`, `sum`, `min`, `max` or `last`. Only with the signal `metrics`.
        filter_ (None | str | Unset): What the points must match, in Tsuga's syntax. Left out, nothing is filtered.
        group_by (list[str] | None | Unset): The field the value is split by. Left out, there is one value a day. At
            most 1.
        label (None | str | Unset): The label the groups fill, only beside a `group_by`. Left out, it is the field's
            name.
    """

    signal: TsugaMetricSignal | str
    aggregate: TsugaMetricAggregate | str
    field: None | str | Unset = UNSET
    percentile: int | None | Unset = UNSET
    time_aggregate: None | TsugaMetricTimeAggregate | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    group_by: list[str] | None | Unset = UNSET
    label: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        signal = self.signal

        aggregate = self.aggregate

        field: None | str | Unset
        if isinstance(self.field, Unset):
            field = UNSET
        else:
            field = self.field

        percentile: int | None | Unset
        if isinstance(self.percentile, Unset):
            percentile = UNSET
        else:
            percentile = self.percentile

        time_aggregate: None | str | Unset
        if isinstance(self.time_aggregate, Unset):
            time_aggregate = UNSET
        else:
            time_aggregate = self.time_aggregate

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        group_by: list[str] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        label: None | str | Unset
        if isinstance(self.label, Unset):
            label = UNSET
        else:
            label = self.label

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "signal": signal,
                "aggregate": aggregate,
            }
        )
        if field is not UNSET:
            field_dict["field"] = field
        if percentile is not UNSET:
            field_dict["percentile"] = percentile
        if time_aggregate is not UNSET:
            field_dict["timeAggregate"] = time_aggregate
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if label is not UNSET:
            field_dict["label"] = label

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        signal = d.pop("signal")

        aggregate = d.pop("aggregate")

        def _parse_field(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        field = _parse_field(d.pop("field", UNSET))

        def _parse_percentile(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        percentile = _parse_percentile(d.pop("percentile", UNSET))

        def _parse_time_aggregate(
            data: object,
        ) -> None | TsugaMetricTimeAggregate | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | TsugaMetricTimeAggregate | str | Unset, data)

        time_aggregate = _parse_time_aggregate(d.pop("timeAggregate", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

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

        def _parse_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label = _parse_label(d.pop("label", UNSET))

        tsuga_metric_query_request = cls(
            signal=signal,
            aggregate=aggregate,
            field=field,
            percentile=percentile,
            time_aggregate=time_aggregate,
            filter_=filter_,
            group_by=group_by,
            label=label,
        )

        return tsuga_metric_query_request
