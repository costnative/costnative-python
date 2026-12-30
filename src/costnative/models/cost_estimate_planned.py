from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostEstimatePlanned")


@_attrs_define
class CostEstimatePlanned:
    """
    Attributes:
        monthly_cost_before (str): What the resources cost a month before the change, in the estimate's currency.
        monthly_cost_after (str): What the resources will cost a month after the change, in the estimate's currency.
        monthly_change (str): The monthly cost after the change less the one before. Positive is a rise.
        unpriced_resource_count (int): How many resources the tool found no price for. They are left out of these
            figures.
    """

    monthly_cost_before: str
    monthly_cost_after: str
    monthly_change: str
    unpriced_resource_count: int

    def to_dict(self) -> dict[str, Any]:
        monthly_cost_before = self.monthly_cost_before

        monthly_cost_after = self.monthly_cost_after

        monthly_change = self.monthly_change

        unpriced_resource_count = self.unpriced_resource_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthlyCostBefore": monthly_cost_before,
                "monthlyCostAfter": monthly_cost_after,
                "monthlyChange": monthly_change,
                "unpricedResourceCount": unpriced_resource_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        monthly_cost_before = d.pop("monthlyCostBefore")

        monthly_cost_after = d.pop("monthlyCostAfter")

        monthly_change = d.pop("monthlyChange")

        unpriced_resource_count = d.pop("unpricedResourceCount")

        cost_estimate_planned = cls(
            monthly_cost_before=monthly_cost_before,
            monthly_cost_after=monthly_cost_after,
            monthly_change=monthly_change,
            unpriced_resource_count=unpriced_resource_count,
        )

        return cost_estimate_planned
