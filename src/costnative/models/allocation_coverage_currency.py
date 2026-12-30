from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.allocation_coverage_pool import AllocationCoveragePool
    from ..models.allocation_coverage_segment import AllocationCoverageSegment


T = TypeVar("T", bound="AllocationCoverageCurrency")


@_attrs_define
class AllocationCoverageCurrency:
    """
    Attributes:
        currency (str): The currency the provider bills in, as an ISO 4217 code. Every amount beside it is in it.
        total_cost (str): The cost over the window, allocated or not.
        direct_cost (str): The cost the rules assign to direct segments, before any share of a pool.
        shared_cost (str): The cost the rules put in the pools of shared segments, before it is split.
        undistributed_shared_cost (str): The part of the shared cost that reached no segment. `unallocated_cost` counts
            it too.
        unallocated_cost (str): The cost no segment has: what no enabled rule claims and the shared cost that reached no
            segment.
        unallocated_record_count (int): How many cost records no enabled rule claims, with those of a pool that reached
            no segment at all.
        record_count (int): How many cost records it covers.
        coverage_percent (float | None): The percent of the cost that is allocated to segments, to four decimals.
            Usually from 0 to 100, and outside it when credits make part of the cost negative. Null when the window's cost
            is zero.
        segments (list[AllocationCoverageSegment]): The direct segments with cost of their own or a share of a pool, the
            largest direct cost first.
        pools (list[AllocationCoveragePool]): Each shared segment's pool and how it was split.
    """

    currency: str
    total_cost: str
    direct_cost: str
    shared_cost: str
    undistributed_shared_cost: str
    unallocated_cost: str
    unallocated_record_count: int
    record_count: int
    coverage_percent: float | None
    segments: list[AllocationCoverageSegment]
    pools: list[AllocationCoveragePool]

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        total_cost = self.total_cost

        direct_cost = self.direct_cost

        shared_cost = self.shared_cost

        undistributed_shared_cost = self.undistributed_shared_cost

        unallocated_cost = self.unallocated_cost

        unallocated_record_count = self.unallocated_record_count

        record_count = self.record_count

        coverage_percent: float | None
        coverage_percent = self.coverage_percent

        segments = []
        for segments_item_data in self.segments:
            segments_item = sent_object("segments_item_data", segments_item_data)

            segments.append(segments_item)

        pools = []
        for pools_item_data in self.pools:
            pools_item = sent_object("pools_item_data", pools_item_data)

            pools.append(pools_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "totalCost": total_cost,
                "directCost": direct_cost,
                "sharedCost": shared_cost,
                "undistributedSharedCost": undistributed_shared_cost,
                "unallocatedCost": unallocated_cost,
                "unallocatedRecordCount": unallocated_record_count,
                "recordCount": record_count,
                "coveragePercent": coverage_percent,
                "segments": segments,
                "pools": pools,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_coverage_pool import AllocationCoveragePool
        from ..models.allocation_coverage_segment import AllocationCoverageSegment

        d = dict(src_dict)
        currency = d.pop("currency")

        total_cost = d.pop("totalCost")

        direct_cost = d.pop("directCost")

        shared_cost = d.pop("sharedCost")

        undistributed_shared_cost = d.pop("undistributedSharedCost")

        unallocated_cost = d.pop("unallocatedCost")

        unallocated_record_count = d.pop("unallocatedRecordCount")

        record_count = d.pop("recordCount")

        def _parse_coverage_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        coverage_percent = _parse_coverage_percent(d.pop("coveragePercent"))

        segments = []
        _segments = d.pop("segments")
        for segments_item_data in _segments:
            segments_item = AllocationCoverageSegment.from_dict(segments_item_data)

            segments.append(segments_item)

        pools = []
        _pools = d.pop("pools")
        for pools_item_data in _pools:
            pools_item = AllocationCoveragePool.from_dict(pools_item_data)

            pools.append(pools_item)

        allocation_coverage_currency = cls(
            currency=currency,
            total_cost=total_cost,
            direct_cost=direct_cost,
            shared_cost=shared_cost,
            undistributed_shared_cost=undistributed_shared_cost,
            unallocated_cost=unallocated_cost,
            unallocated_record_count=unallocated_record_count,
            record_count=record_count,
            coverage_percent=coverage_percent,
            segments=segments,
            pools=pools,
        )

        return allocation_coverage_currency
