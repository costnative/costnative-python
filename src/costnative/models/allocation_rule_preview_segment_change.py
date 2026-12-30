from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationRulePreviewSegmentChange")


@_attrs_define
class AllocationRulePreviewSegmentChange:
    """
    Attributes:
        segment_id (str): The direct segment whose allocated cost would change.
        segment_name (str): The name of the team or other owner of the segment.
        product (str): The product the segment's cost is for.
        cost_center (str): The segment's cost center.
        allocated_cost_before (str): The cost allocated to the segment without the change, its shares of shared cost
            included.
        allocated_cost_after (str): The cost that would be allocated to the segment with the rule, its shares of shared
            cost included.
        change (str): The cost after less the cost before. Positive is a rise.
    """

    segment_id: str
    segment_name: str
    product: str
    cost_center: str
    allocated_cost_before: str
    allocated_cost_after: str
    change: str

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        segment_name = self.segment_name

        product = self.product

        cost_center = self.cost_center

        allocated_cost_before = self.allocated_cost_before

        allocated_cost_after = self.allocated_cost_after

        change = self.change

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "segmentName": segment_name,
                "product": product,
                "costCenter": cost_center,
                "allocatedCostBefore": allocated_cost_before,
                "allocatedCostAfter": allocated_cost_after,
                "change": change,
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

        allocated_cost_before = d.pop("allocatedCostBefore")

        allocated_cost_after = d.pop("allocatedCostAfter")

        change = d.pop("change")

        allocation_rule_preview_segment_change = cls(
            segment_id=segment_id,
            segment_name=segment_name,
            product=product,
            cost_center=cost_center,
            allocated_cost_before=allocated_cost_before,
            allocated_cost_after=allocated_cost_after,
            change=change,
        )

        return allocation_rule_preview_segment_change
