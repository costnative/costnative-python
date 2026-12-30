from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationRulePreviewClaim")


@_attrs_define
class AllocationRulePreviewClaim:
    """
    Attributes:
        allocation_rule_id (str): The allocation rule that claims the cost first.
        allocation_rule_name (str): The allocation rule's name.
        cost (str): The part of the matched cost the rule claims, in the preview's `currency`.
    """

    allocation_rule_id: str
    allocation_rule_name: str
    cost: str

    def to_dict(self) -> dict[str, Any]:
        allocation_rule_id = self.allocation_rule_id

        allocation_rule_name = self.allocation_rule_name

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allocationRuleId": allocation_rule_id,
                "allocationRuleName": allocation_rule_name,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        allocation_rule_id = d.pop("allocationRuleId")

        allocation_rule_name = d.pop("allocationRuleName")

        cost = d.pop("cost")

        allocation_rule_preview_claim = cls(
            allocation_rule_id=allocation_rule_id,
            allocation_rule_name=allocation_rule_name,
            cost=cost,
        )

        return allocation_rule_preview_claim
