from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostAlertsBulkUpdated")


@_attrs_define
class CostAlertsBulkUpdated:
    """
    Attributes:
        updated_count (int): How many cost alerts changed. One that was already as asked is not counted.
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

        cost_alerts_bulk_updated = cls(
            updated_count=updated_count,
        )

        return cost_alerts_bulk_updated
