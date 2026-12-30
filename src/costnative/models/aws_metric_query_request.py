from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.aws_metric_function import AwsMetricFunction
from ..models.aws_metric_query_type import AwsMetricQueryType
from ..models.aws_metric_stat import AwsMetricStat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.aws_metric_dimension_request import AwsMetricDimensionRequest
    from ..models.aws_metric_filter_request import AwsMetricFilterRequest


T = TypeVar("T", bound="AwsMetricQueryRequest")


@_attrs_define
class AwsMetricQueryRequest:
    """
    Attributes:
        type_ (AwsMetricQueryType | str): `metric`, one metric by its dimensions, or `insights`, an aggregate over the
            metrics of a namespace.
        region (str): The Region that is read, such as `eu-central-1`.
        namespace (str): The metric's namespace, such as `AWS/Lambda`.
        metric (str): The metric's name, such as `Invocations`.
        dimensions (list[AwsMetricDimensionRequest] | None | Unset): The dimensions that identify the metric, only with
            the type `metric`. Left out, it has none. At most 30.
        stat (AwsMetricStat | str | None | Unset): The day's statistic: `Sum`, `Average`, `Minimum`, `Maximum` or
            `SampleCount`. Required with the type `metric`, refused with `insights`.
        account_id (None | str | Unset): The source account that is read, as 12 digits, only with the type `metric`.
            Left out, it is the connection's own.
        function (AwsMetricFunction | str | None | Unset): How the metrics are put together: `SUM`, `AVG`, `MIN`, `MAX`
            or `COUNT`. Required with the type `insights`, refused with `metric`.
        schema_keys (list[str] | None | Unset): The dimension names a metric must have, and no other, to be read, only
            with the type `insights`. Left out or null, every metric of the namespace is read, and an empty list reads those
            without a dimension. At most 10.
        filters (list[AwsMetricFilterRequest] | None | Unset): What the metrics' labels must be, only with the type
            `insights`. Left out, nothing is filtered. At most 10.
        group_by (list[str] | None | Unset): The label the value is split by, only with the type `insights`: a
            dimension, `tag.` and a tag key, or AWS.AccountId for the source account. Left out, there is one value a day. At
            most 1.
    """

    type_: AwsMetricQueryType | str
    region: str
    namespace: str
    metric: str
    dimensions: list[AwsMetricDimensionRequest] | None | Unset = UNSET
    stat: AwsMetricStat | str | None | Unset = UNSET
    account_id: None | str | Unset = UNSET
    function: AwsMetricFunction | str | None | Unset = UNSET
    schema_keys: list[str] | None | Unset = UNSET
    filters: list[AwsMetricFilterRequest] | None | Unset = UNSET
    group_by: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        region = self.region

        namespace = self.namespace

        metric = self.metric

        dimensions: list[dict[str, Any]] | None | Unset
        if isinstance(self.dimensions, Unset):
            dimensions = UNSET
        elif isinstance(self.dimensions, list):
            dimensions = []
            for dimensions_type_0_item_data in self.dimensions:
                dimensions_type_0_item = sent_object(
                    "dimensions_type_0_item_data", dimensions_type_0_item_data
                )

                dimensions.append(dimensions_type_0_item)

        else:
            dimensions = self.dimensions

        stat: None | str | Unset
        if isinstance(self.stat, Unset):
            stat = UNSET
        else:
            stat = self.stat

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        function: None | str | Unset
        if isinstance(self.function, Unset):
            function = UNSET
        else:
            function = self.function

        schema_keys: list[str] | None | Unset
        if isinstance(self.schema_keys, Unset):
            schema_keys = UNSET
        elif isinstance(self.schema_keys, list):
            schema_keys = self.schema_keys

        else:
            schema_keys = self.schema_keys

        filters: list[dict[str, Any]] | None | Unset
        if isinstance(self.filters, Unset):
            filters = UNSET
        elif isinstance(self.filters, list):
            filters = []
            for filters_type_0_item_data in self.filters:
                filters_type_0_item = sent_object(
                    "filters_type_0_item_data", filters_type_0_item_data
                )

                filters.append(filters_type_0_item)

        else:
            filters = self.filters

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
                "region": region,
                "namespace": namespace,
                "metric": metric,
            }
        )
        if dimensions is not UNSET:
            field_dict["dimensions"] = dimensions
        if stat is not UNSET:
            field_dict["stat"] = stat
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if function is not UNSET:
            field_dict["function"] = function
        if schema_keys is not UNSET:
            field_dict["schemaKeys"] = schema_keys
        if filters is not UNSET:
            field_dict["filters"] = filters
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.aws_metric_dimension_request import AwsMetricDimensionRequest
        from ..models.aws_metric_filter_request import AwsMetricFilterRequest

        d = dict(src_dict)
        type_ = d.pop("type")

        region = d.pop("region")

        namespace = d.pop("namespace")

        metric = d.pop("metric")

        def _parse_dimensions(
            data: object,
        ) -> list[AwsMetricDimensionRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dimensions_type_0 = []
                _dimensions_type_0 = data
                for dimensions_type_0_item_data in _dimensions_type_0:
                    dimensions_type_0_item = AwsMetricDimensionRequest.from_dict(
                        dimensions_type_0_item_data
                    )

                    dimensions_type_0.append(dimensions_type_0_item)

                return dimensions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AwsMetricDimensionRequest] | None | Unset, data)

        dimensions = _parse_dimensions(d.pop("dimensions", UNSET))

        def _parse_stat(data: object) -> AwsMetricStat | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(AwsMetricStat | str | None | Unset, data)

        stat = _parse_stat(d.pop("stat", UNSET))

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))

        def _parse_function(data: object) -> AwsMetricFunction | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(AwsMetricFunction | str | None | Unset, data)

        function = _parse_function(d.pop("function", UNSET))

        def _parse_schema_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                schema_keys_type_0 = cast(list[str], data)

                return schema_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        schema_keys = _parse_schema_keys(d.pop("schemaKeys", UNSET))

        def _parse_filters(data: object) -> list[AwsMetricFilterRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                filters_type_0 = []
                _filters_type_0 = data
                for filters_type_0_item_data in _filters_type_0:
                    filters_type_0_item = AwsMetricFilterRequest.from_dict(
                        filters_type_0_item_data
                    )

                    filters_type_0.append(filters_type_0_item)

                return filters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AwsMetricFilterRequest] | None | Unset, data)

        filters = _parse_filters(d.pop("filters", UNSET))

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

        aws_metric_query_request = cls(
            type_=type_,
            region=region,
            namespace=namespace,
            metric=metric,
            dimensions=dimensions,
            stat=stat,
            account_id=account_id,
            function=function,
            schema_keys=schema_keys,
            filters=filters,
            group_by=group_by,
        )

        return aws_metric_query_request
