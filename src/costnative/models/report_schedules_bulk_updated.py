from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportSchedulesBulkUpdated")


@_attrs_define
class ReportSchedulesBulkUpdated:
    """
    Attributes:
        updated_count (int): How many report schedules changed. One that already was as asked is not counted.
    """

    updated_count: int

    def to_dict(self) -> dict[str, Any]:
        updated_count = self.updated_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "updatedCount": updated_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        updated_count = d.pop("updatedCount")

        report_schedules_bulk_updated = cls(
            updated_count=updated_count,
        )

        return report_schedules_bulk_updated
