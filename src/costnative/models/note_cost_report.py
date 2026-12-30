from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NoteCostReport")


@_attrs_define
class NoteCostReport:
    """
    Attributes:
        cost_report_id (str): The cost report's ID.
        cost_report_name (str): The cost report's name.
    """

    cost_report_id: str
    cost_report_name: str

    def to_dict(self) -> dict[str, Any]:
        cost_report_id = self.cost_report_id

        cost_report_name = self.cost_report_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costReportId": cost_report_id,
                "costReportName": cost_report_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        cost_report_id = d.pop("costReportId")

        cost_report_name = d.pop("costReportName")

        note_cost_report = cls(
            cost_report_id=cost_report_id,
            cost_report_name=cost_report_name,
        )

        return note_cost_report
