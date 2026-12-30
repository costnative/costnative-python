from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.sql_dialect import SqlDialect

if TYPE_CHECKING:
    from ..models.cost_report_sql_unsupported import CostReportSqlUnsupported


T = TypeVar("T", bound="CostReportSql")


@_attrs_define
class CostReportSql:
    """
    Attributes:
        dialect (SqlDialect | str): The SQL dialect asked for: `bigQuery`, `snowflake`, `athena`, `duckDb` or
            `clickHouse`.
        sql (None | str): The query over your bucket export. It reads `FROM focus_costs`, which you replace with your
            own table. Null when it cannot express one of the report's settings.
        unsupported (list[CostReportSqlUnsupported]): The report's settings the SQL cannot express. Empty when there is
            a query.
    """

    dialect: SqlDialect | str
    sql: None | str
    unsupported: list[CostReportSqlUnsupported]

    def to_dict(self) -> dict[str, Any]:
        dialect = self.dialect

        sql: None | str
        sql = self.sql

        unsupported = []
        for unsupported_item_data in self.unsupported:
            unsupported_item = sent_object(
                "unsupported_item_data", unsupported_item_data
            )

            unsupported.append(unsupported_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dialect": dialect,
                "sql": sql,
                "unsupported": unsupported,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_sql_unsupported import CostReportSqlUnsupported

        d = dict(src_dict)
        dialect = d.pop("dialect")

        def _parse_sql(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        sql = _parse_sql(d.pop("sql"))

        unsupported = []
        _unsupported = d.pop("unsupported")
        for unsupported_item_data in _unsupported:
            unsupported_item = CostReportSqlUnsupported.from_dict(unsupported_item_data)

            unsupported.append(unsupported_item)

        cost_report_sql = cls(
            dialect=dialect,
            sql=sql,
            unsupported=unsupported,
        )

        return cost_report_sql
