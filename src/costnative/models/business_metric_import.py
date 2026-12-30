from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BusinessMetricImport")


@_attrs_define
class BusinessMetricImport:
    """
    Attributes:
        created_count (int): How many of the values are new to the metric.
        updated_count (int): How many of the values took the place of a different amount.
        unchanged_count (int): How many of the values the metric already had with the same amount.
    """

    created_count: int
    updated_count: int
    unchanged_count: int

    def to_dict(self) -> dict[str, Any]:
        created_count = self.created_count

        updated_count = self.updated_count

        unchanged_count = self.unchanged_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "createdCount": created_count,
                "updatedCount": updated_count,
                "unchangedCount": unchanged_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        created_count = d.pop("createdCount")

        updated_count = d.pop("updatedCount")

        unchanged_count = d.pop("unchangedCount")

        business_metric_import = cls(
            created_count=created_count,
            updated_count=updated_count,
            unchanged_count=unchanged_count,
        )

        return business_metric_import
