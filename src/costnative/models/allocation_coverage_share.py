from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationCoverageShare")


@_attrs_define
class AllocationCoverageShare:
    """
    Attributes:
        segment_id (str): The direct segment that receives the share.
        cost (str): The segment's share of the pool, as an amount.
        percent (float | None): The segment's share in percent of the pool's cost, to four decimals. Null when that cost
            is zero.
    """

    segment_id: str
    cost: str
    percent: float | None

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        cost = self.cost

        percent: float | None
        percent = self.percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "cost": cost,
                "percent": percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        cost = d.pop("cost")

        def _parse_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        percent = _parse_percent(d.pop("percent"))

        allocation_coverage_share = cls(
            segment_id=segment_id,
            cost=cost,
            percent=percent,
        )

        return allocation_coverage_share
