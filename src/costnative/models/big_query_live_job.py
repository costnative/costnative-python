from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.big_query_live_job_outcome import BigQueryLiveJobOutcome

if TYPE_CHECKING:
    from ..models.big_query_job_stage_usage import BigQueryJobStageUsage
    from ..models.big_query_table_reference import BigQueryTableReference


T = TypeVar("T", bound="BigQueryLiveJob")


@_attrs_define
class BigQueryLiveJob:
    """
    Attributes:
        outcome (BigQueryLiveJobOutcome | str): Whether Google answered: `read`, or why there is nothing. `off` means
            the connection does not read statements, `refused` that Google did not allow it, `notFound` that Google no
            longer has the job, and `unavailable` that it cannot be read just now.
        statement (None | str): The job's SQL. Null unless `outcome` is `read`.
        tables (list[BigQueryTableReference]): The tables the job read, in the projects the workspace covers. Empty
            unless `outcome` is `read`.
        has_other_tables (bool): Whether the job also read tables in projects the workspace does not cover. `false`
            unless `outcome` is `read`.
        stages (list[BigQueryJobStageUsage]): The stages of the job's execution plan. Empty unless `outcome` is `read`.
    """

    outcome: BigQueryLiveJobOutcome | str
    statement: None | str
    tables: list[BigQueryTableReference]
    has_other_tables: bool
    stages: list[BigQueryJobStageUsage]

    def to_dict(self) -> dict[str, Any]:
        outcome = self.outcome

        statement: None | str
        statement = self.statement

        tables = []
        for tables_item_data in self.tables:
            tables_item = sent_object("tables_item_data", tables_item_data)

            tables.append(tables_item)

        has_other_tables = self.has_other_tables

        stages = []
        for stages_item_data in self.stages:
            stages_item = sent_object("stages_item_data", stages_item_data)

            stages.append(stages_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "outcome": outcome,
                "statement": statement,
                "tables": tables,
                "hasOtherTables": has_other_tables,
                "stages": stages,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.big_query_job_stage_usage import BigQueryJobStageUsage
        from ..models.big_query_table_reference import BigQueryTableReference

        d = dict(src_dict)
        outcome = d.pop("outcome")

        def _parse_statement(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        statement = _parse_statement(d.pop("statement"))

        tables = []
        _tables = d.pop("tables")
        for tables_item_data in _tables:
            tables_item = BigQueryTableReference.from_dict(tables_item_data)

            tables.append(tables_item)

        has_other_tables = d.pop("hasOtherTables")

        stages = []
        _stages = d.pop("stages")
        for stages_item_data in _stages:
            stages_item = BigQueryJobStageUsage.from_dict(stages_item_data)

            stages.append(stages_item)

        big_query_live_job = cls(
            outcome=outcome,
            statement=statement,
            tables=tables,
            has_other_tables=has_other_tables,
            stages=stages,
        )

        return big_query_live_job
