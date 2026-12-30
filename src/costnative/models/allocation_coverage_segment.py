from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationCoverageSegment")


@_attrs_define
class AllocationCoverageSegment:
    """
    Attributes:
        segment_id (str): The segment's ID.
        segment_name (str): The name of the team or other owner of the segment.
        product (str): The product the segment's cost is for.
        cost_center (str): The segment's cost center.
        direct_cost (str): The cost the rules assign to the segment directly.
        shared_cost (str): The segment's shares of the pools of shared segments.
        allocated_cost (str): The segment's direct cost and its shares of shared cost together.
        record_count (int): How many cost records the rules assign to the segment directly.
    """

    segment_id: str
    segment_name: str
    product: str
    cost_center: str
    direct_cost: str
    shared_cost: str
    allocated_cost: str
    record_count: int

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        segment_name = self.segment_name

        product = self.product

        cost_center = self.cost_center

        direct_cost = self.direct_cost

        shared_cost = self.shared_cost

        allocated_cost = self.allocated_cost

        record_count = self.record_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "segmentName": segment_name,
                "product": product,
                "costCenter": cost_center,
                "directCost": direct_cost,
                "sharedCost": shared_cost,
                "allocatedCost": allocated_cost,
                "recordCount": record_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        segment_name = d.pop("segmentName")

        product = d.pop("product")

        cost_center = d.pop("costCenter")

        direct_cost = d.pop("directCost")

        shared_cost = d.pop("sharedCost")

        allocated_cost = d.pop("allocatedCost")

        record_count = d.pop("recordCount")

        allocation_coverage_segment = cls(
            segment_id=segment_id,
            segment_name=segment_name,
            product=product,
            cost_center=cost_center,
            direct_cost=direct_cost,
            shared_cost=shared_cost,
            allocated_cost=allocated_cost,
            record_count=record_count,
        )

        return allocation_coverage_segment
