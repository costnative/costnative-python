from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.metric_source_aggregation import MetricSourceAggregation
from ..types import UNSET, Unset

T = TypeVar("T", bound="BigQueryTableMetricQueryRequest")


@_attrs_define
class BigQueryTableMetricQueryRequest:
    """
    Attributes:
        table (str): The table, as project.dataset.table.
        date_column (str): The column that holds the day.
        value_column (str): The column that holds the value.
        aggregation (MetricSourceAggregation | str): How a day's rows are put together: `sum`, `average`, `minimum`,
            `maximum` or `count`.
        label_columns (list[str] | None | Unset): The columns that fill the metric's label columns. Left out, none does.
            At most 5.
    """

    table: str
    date_column: str
    value_column: str
    aggregation: MetricSourceAggregation | str
    label_columns: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        table = self.table

        date_column = self.date_column

        value_column = self.value_column

        aggregation = self.aggregation

        label_columns: list[str] | None | Unset
        if isinstance(self.label_columns, Unset):
            label_columns = UNSET
        elif isinstance(self.label_columns, list):
            label_columns = self.label_columns

        else:
            label_columns = self.label_columns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "table": table,
                "dateColumn": date_column,
                "valueColumn": value_column,
                "aggregation": aggregation,
            }
        )
        if label_columns is not UNSET:
            field_dict["labelColumns"] = label_columns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        table = d.pop("table")

        date_column = d.pop("dateColumn")

        value_column = d.pop("valueColumn")

        aggregation = d.pop("aggregation")

        def _parse_label_columns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_columns_type_0 = cast(list[str], data)

                return label_columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        label_columns = _parse_label_columns(d.pop("labelColumns", UNSET))

        big_query_table_metric_query_request = cls(
            table=table,
            date_column=date_column,
            value_column=value_column,
            aggregation=aggregation,
            label_columns=label_columns,
        )

        return big_query_table_metric_query_request
