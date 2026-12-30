from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="BusinessMetricValuesDeleted")


@_attrs_define
class BusinessMetricValuesDeleted:
    """
    Attributes:
        deleted_count (int): How many values by the day were deleted. The hours of a metric by the hour go with their
            days and are not counted.
    """

    deleted_count: int

    def to_dict(self) -> dict[str, Any]:
        deleted_count = self.deleted_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "deletedCount": deleted_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        deleted_count = d.pop("deletedCount")

        business_metric_values_deleted = cls(
            deleted_count=deleted_count,
        )

        return business_metric_values_deleted
