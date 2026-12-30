from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gcp_metric_aligner import GcpMetricAligner
from ..models.gcp_metric_query_type import GcpMetricQueryType
from ..models.gcp_metric_reducer import GcpMetricReducer
from ..types import UNSET, Unset

T = TypeVar("T", bound="GcpMetricQueryRequest")


@_attrs_define
class GcpMetricQueryRequest:
    """
    Attributes:
        type_ (GcpMetricQueryType | str): `timeSeries`, a time series by its filter, or `promql`.
        project_id (str): The ID of the project that is read.
        filter_ (None | str | Unset): The monitoring filter that finds the time series. Required with the type
            `timeSeries`, refused with `promql`.
        aligner (GcpMetricAligner | str | None | Unset): How a series' day is put together: `delta`, `sum`, `mean`,
            `min`, `max` or `count`. Required with the type `timeSeries`, refused with `promql`.
        reducer (GcpMetricReducer | str | None | Unset): How the series of a group are put together: `sum`, `mean`,
            `min`, `max` or `count`. Required with the type `timeSeries`, refused with `promql`.
        group_by (list[str] | None | Unset): The labels the value is split by, only with the type `timeSeries`. A PromQL
            query names its own. At most 2.
        query (None | str | Unset): The PromQL query. Required with the type `promql`, refused with `timeSeries`.
    """

    type_: GcpMetricQueryType | str
    project_id: str
    filter_: None | str | Unset = UNSET
    aligner: GcpMetricAligner | str | None | Unset = UNSET
    reducer: GcpMetricReducer | str | None | Unset = UNSET
    group_by: list[str] | None | Unset = UNSET
    query: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        project_id = self.project_id

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        aligner: None | str | Unset
        if isinstance(self.aligner, Unset):
            aligner = UNSET
        else:
            aligner = self.aligner

        reducer: None | str | Unset
        if isinstance(self.reducer, Unset):
            reducer = UNSET
        else:
            reducer = self.reducer

        group_by: list[str] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        query: None | str | Unset
        if isinstance(self.query, Unset):
            query = UNSET
        else:
            query = self.query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "projectId": project_id,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if aligner is not UNSET:
            field_dict["aligner"] = aligner
        if reducer is not UNSET:
            field_dict["reducer"] = reducer
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if query is not UNSET:
            field_dict["query"] = query

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        project_id = d.pop("projectId")

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_aligner(data: object) -> GcpMetricAligner | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(GcpMetricAligner | str | None | Unset, data)

        aligner = _parse_aligner(d.pop("aligner", UNSET))

        def _parse_reducer(data: object) -> GcpMetricReducer | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(GcpMetricReducer | str | None | Unset, data)

        reducer = _parse_reducer(d.pop("reducer", UNSET))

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

        def _parse_query(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        query = _parse_query(d.pop("query", UNSET))

        gcp_metric_query_request = cls(
            type_=type_,
            project_id=project_id,
            filter_=filter_,
            aligner=aligner,
            reducer=reducer,
            group_by=group_by,
            query=query,
        )

        return gcp_metric_query_request
