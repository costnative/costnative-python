from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.aws_metric_function import AwsMetricFunction
from ..models.aws_metric_query_type import AwsMetricQueryType
from ..models.aws_metric_stat import AwsMetricStat

if TYPE_CHECKING:
    from ..models.aws_metric_dimension import AwsMetricDimension
    from ..models.aws_metric_filter import AwsMetricFilter


T = TypeVar("T", bound="AwsMetricQuery")


@_attrs_define
class AwsMetricQuery:
    """
    Attributes:
        type_ (AwsMetricQueryType | str): `metric`, one metric by its dimensions, or `insights`, an aggregate over the
            metrics of a namespace.
        region (str): The Region that is read, such as `eu-central-1`.
        namespace (str): The metric's namespace, such as `AWS/Lambda`.
        metric (str): The metric's name, such as `Invocations`.
        dimensions (list[AwsMetricDimension] | None): The dimensions that identify the metric. Null with the type
            `insights`.
        stat (AwsMetricStat | str | None): The day's statistic, such as `Sum`. Null with the type `insights`.
        account_id (None | str): The source account that is read. Null when it is the connection's own, and with the
            type `insights`.
        function (AwsMetricFunction | str | None): How the metrics are put together, such as `SUM`. Null with the type
            `metric`.
        schema_keys (list[str] | None): The dimension names a metric must have, and no other, to be read. Empty when
            those without a dimension are. Null when every metric of the namespace is, and with the type `metric`.
        filters (list[AwsMetricFilter] | None): What the metrics' labels must be. Null with the type `metric`.
        group_by (list[str] | None): The label the value is split by. Empty when there is one value a day, and null with
            the type `metric`. At most 1.
    """

    type_: AwsMetricQueryType | str
    region: str
    namespace: str
    metric: str
    dimensions: list[AwsMetricDimension] | None
    stat: AwsMetricStat | str | None
    account_id: None | str
    function: AwsMetricFunction | str | None
    schema_keys: list[str] | None
    filters: list[AwsMetricFilter] | None
    group_by: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        region = self.region

        namespace = self.namespace

        metric = self.metric

        dimensions: list[dict[str, Any]] | None
        if isinstance(self.dimensions, list):
            dimensions = []
            for dimensions_type_0_item_data in self.dimensions:
                dimensions_type_0_item = sent_object(
                    "dimensions_type_0_item_data", dimensions_type_0_item_data
                )

                dimensions.append(dimensions_type_0_item)

        else:
            dimensions = self.dimensions

        stat: None | str
        stat = self.stat

        account_id: None | str
        account_id = self.account_id

        function: None | str
        function = self.function

        schema_keys: list[str] | None
        if isinstance(self.schema_keys, list):
            schema_keys = self.schema_keys

        else:
            schema_keys = self.schema_keys

        filters: list[dict[str, Any]] | None
        if isinstance(self.filters, list):
            filters = []
            for filters_type_0_item_data in self.filters:
                filters_type_0_item = sent_object(
                    "filters_type_0_item_data", filters_type_0_item_data
                )

                filters.append(filters_type_0_item)

        else:
            filters = self.filters

        group_by: list[str] | None
        if isinstance(self.group_by, list):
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
                "dimensions": dimensions,
                "stat": stat,
                "accountId": account_id,
                "function": function,
                "schemaKeys": schema_keys,
                "filters": filters,
                "groupBy": group_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.aws_metric_dimension import AwsMetricDimension
        from ..models.aws_metric_filter import AwsMetricFilter

        d = dict(src_dict)
        type_ = d.pop("type")

        region = d.pop("region")

        namespace = d.pop("namespace")

        metric = d.pop("metric")

        def _parse_dimensions(data: object) -> list[AwsMetricDimension] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                dimensions_type_0 = []
                _dimensions_type_0 = data
                for dimensions_type_0_item_data in _dimensions_type_0:
                    dimensions_type_0_item = AwsMetricDimension.from_dict(
                        dimensions_type_0_item_data
                    )

                    dimensions_type_0.append(dimensions_type_0_item)

                return dimensions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AwsMetricDimension] | None, data)

        dimensions = _parse_dimensions(d.pop("dimensions"))

        def _parse_stat(data: object) -> AwsMetricStat | str | None:
            if data is None:
                return data
            return cast(AwsMetricStat | str | None, data)

        stat = _parse_stat(d.pop("stat"))

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        def _parse_function(data: object) -> AwsMetricFunction | str | None:
            if data is None:
                return data
            return cast(AwsMetricFunction | str | None, data)

        function = _parse_function(d.pop("function"))

        def _parse_schema_keys(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                schema_keys_type_0 = cast(list[str], data)

                return schema_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        schema_keys = _parse_schema_keys(d.pop("schemaKeys"))

        def _parse_filters(data: object) -> list[AwsMetricFilter] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                filters_type_0 = []
                _filters_type_0 = data
                for filters_type_0_item_data in _filters_type_0:
                    filters_type_0_item = AwsMetricFilter.from_dict(
                        filters_type_0_item_data
                    )

                    filters_type_0.append(filters_type_0_item)

                return filters_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[AwsMetricFilter] | None, data)

        filters = _parse_filters(d.pop("filters"))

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

        aws_metric_query = cls(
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

        return aws_metric_query
