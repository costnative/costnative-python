from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportScheduleRunResent")


@_attrs_define
class ReportScheduleRunResent:
    """
    Attributes:
        resent_count (int): How many failed deliveries are sent again.
        added_count (int): How many notification channels the run was never sent to now get its message.
    """

    resent_count: int
    added_count: int

    def to_dict(self) -> dict[str, Any]:
        resent_count = self.resent_count

        added_count = self.added_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "resentCount": resent_count,
                "addedCount": added_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        resent_count = d.pop("resentCount")

        added_count = d.pop("addedCount")

        report_schedule_run_resent = cls(
            resent_count=resent_count,
            added_count=added_count,
        )

        return report_schedule_run_resent
