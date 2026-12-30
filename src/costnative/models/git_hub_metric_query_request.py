from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GitHubMetricQueryRequest")


@_attrs_define
class GitHubMetricQueryRequest:
    """
    Attributes:
        metric (str): The metric that is read, one of GitHub, such as `pull_requests.merged`.
        group_by (list[str] | None | Unset): The dimensions of the metric the value is split by, each filling the
            metric's label of that name. Left out, there is one value a day. At most 5.
        filters (dict[str, str] | None | Unset): The value a dimension must have, by dimension. Left out, nothing is
            filtered. At most 20.
    """

    metric: str
    group_by: list[str] | None | Unset = UNSET
    filters: dict[str, str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        metric = self.metric

        group_by: list[str] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        filters: dict[str, str] | None | Unset
        if isinstance(self.filters, Unset):
            filters = UNSET
        else:
            filters = self.filters

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "metric": metric,
            }
        )
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if filters is not UNSET:
            field_dict["filters"] = filters

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        metric = d.pop("metric")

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

        def _parse_filters(data: object) -> dict[str, str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(dict[str, str] | None | Unset, data)

        filters = _parse_filters(d.pop("filters", UNSET))

        git_hub_metric_query_request = cls(
            metric=metric,
            group_by=group_by,
            filters=filters,
        )

        return git_hub_metric_query_request
