from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.metric_source_aggregation import MetricSourceAggregation

T = TypeVar("T", bound="BigQueryTableMetricQuery")


@_attrs_define
class BigQueryTableMetricQuery:
    """
    Attributes:
        table (str): The table, as project.dataset.table.
        date_column (str): The column that holds the day.
        value_column (str): The column that holds the value.
        aggregation (MetricSourceAggregation | str): How a day's rows are put together: `sum`, `average`, `minimum`,
            `maximum` or `count`.
        label_columns (list[str]): The columns that fill the metric's label columns. Empty when none does.
    """

    table: str
    date_column: str
    value_column: str
    aggregation: MetricSourceAggregation | str
    label_columns: list[str]

    def to_dict(self) -> dict[str, Any]:
        table = self.table

        date_column = self.date_column

        value_column = self.value_column

        aggregation = self.aggregation

        label_columns = self.label_columns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "table": table,
                "dateColumn": date_column,
                "valueColumn": value_column,
                "aggregation": aggregation,
                "labelColumns": label_columns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        table = d.pop("table")

        date_column = d.pop("dateColumn")

        value_column = d.pop("valueColumn")

        aggregation = d.pop("aggregation")

        label_columns = cast(list[str], d.pop("labelColumns"))

        big_query_table_metric_query = cls(
            table=table,
            date_column=date_column,
            value_column=value_column,
            aggregation=aggregation,
            label_columns=label_columns,
        )

        return big_query_table_metric_query
