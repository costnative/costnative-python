from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AiUsageMetricQuery")


@_attrs_define
class AiUsageMetricQuery:
    """
    Attributes:
        metric (str): The metric that is read. Always `ai.tokens`.
        group_by (list[str]): The dimensions the value is split by, each filling the metric's label of that name:
            `team`, `repository`, `feature`, `customer`, `environment`, `ai:model` or `ai:token_type`. Empty when there is
            one value a day.
        filters (dict[str, str]): The value a dimension must have, by dimension. Empty when nothing is filtered.
    """

    metric: str
    group_by: list[str]
    filters: dict[str, str]

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric

        group_by = self.group_by

        filters = self.filters

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metric": metric,
                "groupBy": group_by,
                "filters": filters,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        metric = d.pop("metric")

        group_by = cast(list[str], d.pop("groupBy"))

        filters = d.pop("filters")

        ai_usage_metric_query = cls(
            metric=metric,
            group_by=group_by,
            filters=filters,
        )

        return ai_usage_metric_query
