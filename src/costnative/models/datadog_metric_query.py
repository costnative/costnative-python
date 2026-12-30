from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.datadog_metric_query_type import DatadogMetricQueryType
from ..models.metric_source_aggregation import MetricSourceAggregation

T = TypeVar("T", bound="DatadogMetricQuery")


@_attrs_define
class DatadogMetricQuery:
    """
    Attributes:
        type_ (DatadogMetricQueryType | str): `metrics`, a metric query, or `ciPipelines`, the pipelines a search finds.
        query (None | str): The metric query, in Datadog's syntax. Null with the type `ciPipelines`.
        search (None | str): The search for pipelines, in Datadog's syntax. Null with the type `metrics`.
        aggregation (MetricSourceAggregation | str): How a day's points are put together, such as `sum`.
        measure (None | str): The measure that is aggregated. Null for the aggregation `count`, and with the type
            `metrics`.
        group_by (list[str] | None): The facets the value is split by. Null with the type `metrics`, whose query names
            its own groups.
    """

    type_: DatadogMetricQueryType | str
    query: None | str
    search: None | str
    aggregation: MetricSourceAggregation | str
    measure: None | str
    group_by: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        query: None | str
        query = self.query

        search: None | str
        search = self.search

        aggregation = self.aggregation

        measure: None | str
        measure = self.measure

        group_by: list[str] | None
        if isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "query": query,
                "search": search,
                "aggregation": aggregation,
                "measure": measure,
                "groupBy": group_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_query(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        query = _parse_query(d.pop("query"))

        def _parse_search(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        search = _parse_search(d.pop("search"))

        aggregation = d.pop("aggregation")

        def _parse_measure(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        measure = _parse_measure(d.pop("measure"))

        def _parse_group_by(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = cast(list[str], data)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        group_by = _parse_group_by(d.pop("groupBy"))

        datadog_metric_query = cls(
            type_=type_,
            query=query,
            search=search,
            aggregation=aggregation,
            measure=measure,
            group_by=group_by,
        )

        return datadog_metric_query
