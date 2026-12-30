from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.gcp_metric_aligner import GcpMetricAligner
from ..models.gcp_metric_query_type import GcpMetricQueryType
from ..models.gcp_metric_reducer import GcpMetricReducer

T = TypeVar("T", bound="GcpMetricQuery")


@_attrs_define
class GcpMetricQuery:
    """
    Attributes:
        type_ (GcpMetricQueryType | str): `timeSeries`, a time series by its filter, or `promql`.
        project_id (str): The ID of the project that is read.
        filter_ (None | str): The monitoring filter that finds the time series. Null with the type `promql`.
        aligner (GcpMetricAligner | str | None): How a series' day is put together, such as `delta`. Null with the type
            `promql`.
        reducer (GcpMetricReducer | str | None): How the series of a group are put together, such as `sum`. Null with
            the type `promql`.
        group_by (list[str] | None): The labels the value is split by. Null with the type `promql`, whose query names
            its own.
        query (None | str): The PromQL query. Null with the type `timeSeries`.
    """

    type_: GcpMetricQueryType | str
    project_id: str
    filter_: None | str
    aligner: GcpMetricAligner | str | None
    reducer: GcpMetricReducer | str | None
    group_by: list[str] | None
    query: None | str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        project_id = self.project_id

        filter_: None | str
        filter_ = self.filter_

        aligner: None | str
        aligner = self.aligner

        reducer: None | str
        reducer = self.reducer

        group_by: list[str] | None
        if isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        query: None | str
        query = self.query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "projectId": project_id,
                "filter": filter_,
                "aligner": aligner,
                "reducer": reducer,
                "groupBy": group_by,
                "query": query,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        project_id = d.pop("projectId")

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_aligner(data: object) -> GcpMetricAligner | str | None:
            if data is None:
                return data
            return cast(GcpMetricAligner | str | None, data)

        aligner = _parse_aligner(d.pop("aligner"))

        def _parse_reducer(data: object) -> GcpMetricReducer | str | None:
            if data is None:
                return data
            return cast(GcpMetricReducer | str | None, data)

        reducer = _parse_reducer(d.pop("reducer"))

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

        def _parse_query(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        query = _parse_query(d.pop("query"))

        gcp_metric_query = cls(
            type_=type_,
            project_id=project_id,
            filter_=filter_,
            aligner=aligner,
            reducer=reducer,
            group_by=group_by,
            query=query,
        )

        return gcp_metric_query
