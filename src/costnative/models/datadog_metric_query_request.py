from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.datadog_metric_query_type import DatadogMetricQueryType
from ..models.metric_source_aggregation import MetricSourceAggregation
from ..types import UNSET, Unset

T = TypeVar("T", bound="DatadogMetricQueryRequest")


@_attrs_define
class DatadogMetricQueryRequest:
    """
    Attributes:
        type_ (DatadogMetricQueryType | str): `metrics`, a metric query, or `ciPipelines`, the pipelines a search finds.
        query (None | str | Unset): The metric query, in Datadog's syntax. Required with the type `metrics`, refused
            with `ciPipelines`.
        search (None | str | Unset): The search for pipelines, in Datadog's syntax, only with the type `ciPipelines`.
        aggregation (MetricSourceAggregation | str | None | Unset): How a day's points are put together: `sum`,
            `average`, `minimum`, `maximum` or `count`.
        measure (None | str | Unset): The measure that is aggregated, only with the type `ciPipelines`. Required but for
            the aggregation `count`.
        group_by (list[str] | None | Unset): The facets the value is split by, only with the type `ciPipelines`. A
            metric query names its own groups. At most 2.
    """

    type_: DatadogMetricQueryType | str
    query: None | str | Unset = UNSET
    search: None | str | Unset = UNSET
    aggregation: MetricSourceAggregation | str | None | Unset = UNSET
    measure: None | str | Unset = UNSET
    group_by: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        search: None | str | Unset
        if isinstance(self.search, Unset):
            search = UNSET
        else:
            search = self.search

        aggregation: None | str | Unset
        if isinstance(self.aggregation, Unset):
            aggregation = UNSET
        else:
            aggregation = self.aggregation

        measure: None | str | Unset
        if isinstance(self.measure, Unset):
            measure = UNSET
        else:
            measure = self.measure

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
            }
        )
        if query is not UNSET:
            field_dict["query"] = query
        if search is not UNSET:
            field_dict["search"] = search
        if aggregation is not UNSET:
            field_dict["aggregation"] = aggregation
        if measure is not UNSET:
            field_dict["measure"] = measure
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        def _parse_search(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        search = _parse_search(d.pop("search", UNSET))

        def _parse_aggregation(
            data: object,
        ) -> MetricSourceAggregation | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(MetricSourceAggregation | str | None | Unset, data)

        aggregation = _parse_aggregation(d.pop("aggregation", UNSET))

        def _parse_measure(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        measure = _parse_measure(d.pop("measure", UNSET))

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

        datadog_metric_query_request = cls(
            type_=type_,
            query=query,
            search=search,
            aggregation=aggregation,
            measure=measure,
            group_by=group_by,
        )

        return datadog_metric_query_request
