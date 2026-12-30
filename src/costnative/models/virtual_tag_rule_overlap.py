from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.virtual_tag_rule_claim import VirtualTagRuleClaim


T = TypeVar("T", bound="VirtualTagRuleOverlap")


@_attrs_define
class VirtualTagRuleOverlap:
    """
    Attributes:
        rule_index (int): The rule's place in `rules`, counted from 0.
        matched_cost (str): The cost the rule's filter matches, whether or not the rule gives it its value.
        claimed_cost (str): The part of the matched cost that this rule gives its value.
        earlier_claims (list[VirtualTagRuleClaim]): The tag keys and rules before it that give the rest of the matched
            cost a value.
    """

    rule_index: int
    matched_cost: str
    claimed_cost: str
    earlier_claims: list[VirtualTagRuleClaim]

    def to_dict(self) -> dict[str, Any]:
        rule_index = self.rule_index

        matched_cost = self.matched_cost

        claimed_cost = self.claimed_cost

        earlier_claims = []
        for earlier_claims_item_data in self.earlier_claims:
            earlier_claims_item = sent_object(
                "earlier_claims_item_data", earlier_claims_item_data
            )

            earlier_claims.append(earlier_claims_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ruleIndex": rule_index,
                "matchedCost": matched_cost,
                "claimedCost": claimed_cost,
                "earlierClaims": earlier_claims,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule_claim import VirtualTagRuleClaim

        d = dict(src_dict)
        rule_index = d.pop("ruleIndex")

        matched_cost = d.pop("matchedCost")

        claimed_cost = d.pop("claimedCost")

        earlier_claims = []
        _earlier_claims = d.pop("earlierClaims")
        for earlier_claims_item_data in _earlier_claims:
            earlier_claims_item = VirtualTagRuleClaim.from_dict(
                earlier_claims_item_data
            )

            earlier_claims.append(earlier_claims_item)

        virtual_tag_rule_overlap = cls(
            rule_index=rule_index,
            matched_cost=matched_cost,
            claimed_cost=claimed_cost,
            earlier_claims=earlier_claims,
        )

        return virtual_tag_rule_overlap
