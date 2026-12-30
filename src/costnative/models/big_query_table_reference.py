from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BigQueryTableReference")


@_attrs_define
class BigQueryTableReference:
    """
    Attributes:
        project_id (str): The ID of the Google Cloud project the table is in.
        dataset (str): The dataset the table is in.
        table (str): The table's name.
    """

    project_id: str
    dataset: str
    table: str

    def to_dict(self) -> dict[str, Any]:
        project_id = self.project_id

        dataset = self.dataset

        table = self.table

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "projectId": project_id,
                "dataset": dataset,
                "table": table,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        project_id = d.pop("projectId")

        dataset = d.pop("dataset")

        table = d.pop("table")

        big_query_table_reference = cls(
            project_id=project_id,
            dataset=dataset,
            table=table,
        )

        return big_query_table_reference
