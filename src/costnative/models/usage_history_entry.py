from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="UsageHistoryEntry")


@_attrs_define
class UsageHistoryEntry:
    """
    Attributes:
        month (str): The month, such as `2026-06`.
        collected_record_count (int): How many cost records collected in the month counted toward the plan's monthly
            limit.
        collected_bytes (int): How much cost data was collected in the month, in bytes.
        tracked_spend (None | str): The cost of all the organization's connections in the month. Null unless the token
            may read costs (`viewCosts`) in every workspace.
    """

    month: str
    collected_record_count: int
    collected_bytes: int
    tracked_spend: None | str

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        collected_record_count = self.collected_record_count

        collected_bytes = self.collected_bytes

        tracked_spend: None | str
        tracked_spend = self.tracked_spend

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "collectedRecordCount": collected_record_count,
                "collectedBytes": collected_bytes,
                "trackedSpend": tracked_spend,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        month = d.pop("month")

        collected_record_count = d.pop("collectedRecordCount")

        collected_bytes = d.pop("collectedBytes")

        def _parse_tracked_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracked_spend = _parse_tracked_spend(d.pop("trackedSpend"))

        usage_history_entry = cls(
            month=month,
            collected_record_count=collected_record_count,
            collected_bytes=collected_bytes,
            tracked_spend=tracked_spend,
        )

        return usage_history_entry
