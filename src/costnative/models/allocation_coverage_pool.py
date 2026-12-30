from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.segment_split_method import SegmentSplitMethod

if TYPE_CHECKING:
    from ..models.allocation_coverage_share import AllocationCoverageShare
    from ..models.allocation_coverage_undistributed import (
        AllocationCoverageUndistributed,
    )


T = TypeVar("T", bound="AllocationCoveragePool")


@_attrs_define
class AllocationCoveragePool:
    """
    Attributes:
        segment_id (str): The shared segment's ID.
        segment_name (None | str): The shared segment's name. Null when it has none.
        method (SegmentSplitMethod | str): How the pool is split: by each direct segment's positive cost in the calendar
            month (`proportional`), in equal shares (`even`), by fixed percentages (`percent`) or by a business metric's
            usage each day (`businessMetric`).
        cost (str): The cost the rules put in the pool.
        distributed_cost (str): The part of the pool that reached segments. The shares add up to it exactly.
        rounding_cost (str): The rounding remainder, which the last share holds so that the shares add up exactly.
        record_count (int): How many cost records are in the pool.
        shares (list[AllocationCoverageShare]): Each segment's share of the pool, in the order of the split.
        undistributed (AllocationCoverageUndistributed | None): Why part of a business metric split's pool reached no
            segment. Null for any other split.
    """

    segment_id: str
    segment_name: None | str
    method: SegmentSplitMethod | str
    cost: str
    distributed_cost: str
    rounding_cost: str
    record_count: int
    shares: list[AllocationCoverageShare]
    undistributed: AllocationCoverageUndistributed | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.allocation_coverage_undistributed import (
            AllocationCoverageUndistributed,
        )

        segment_id = self.segment_id

        segment_name: None | str
        segment_name = self.segment_name

        method = self.method

        cost = self.cost

        distributed_cost = self.distributed_cost

        rounding_cost = self.rounding_cost

        record_count = self.record_count

        shares = []
        for shares_item_data in self.shares:
            shares_item = sent_object("shares_item_data", shares_item_data)

            shares.append(shares_item)

        undistributed: dict[str, Any] | None
        if isinstance(self.undistributed, (AllocationCoverageUndistributed, Mapping)):
            undistributed = sent_object("undistributed", self.undistributed)

        else:
            undistributed = self.undistributed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "segmentName": segment_name,
                "method": method,
                "cost": cost,
                "distributedCost": distributed_cost,
                "roundingCost": rounding_cost,
                "recordCount": record_count,
                "shares": shares,
                "undistributed": undistributed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_coverage_share import AllocationCoverageShare
        from ..models.allocation_coverage_undistributed import (
            AllocationCoverageUndistributed,
        )

        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        def _parse_segment_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_name = _parse_segment_name(d.pop("segmentName"))

        method = d.pop("method")

        cost = d.pop("cost")

        distributed_cost = d.pop("distributedCost")

        rounding_cost = d.pop("roundingCost")

        record_count = d.pop("recordCount")

        shares = []
        _shares = d.pop("shares")
        for shares_item_data in _shares:
            shares_item = AllocationCoverageShare.from_dict(shares_item_data)

            shares.append(shares_item)

        def _parse_undistributed(
            data: object,
        ) -> AllocationCoverageUndistributed | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                undistributed_type_0 = AllocationCoverageUndistributed.from_dict(data)

                return undistributed_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AllocationCoverageUndistributed | None, data)

        undistributed = _parse_undistributed(d.pop("undistributed"))

        allocation_coverage_pool = cls(
            segment_id=segment_id,
            segment_name=segment_name,
            method=method,
            cost=cost,
            distributed_cost=distributed_cost,
            rounding_cost=rounding_cost,
            record_count=record_count,
            shares=shares,
            undistributed=undistributed,
        )

        return allocation_coverage_pool
