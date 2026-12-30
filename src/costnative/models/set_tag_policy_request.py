from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.tag_policy_rule_request import TagPolicyRuleRequest


T = TypeVar("T", bound="SetTagPolicyRequest")


@_attrs_define
class SetTagPolicyRequest:
    """
    Attributes:
        rules (list[TagPolicyRuleRequest]): The policy's rules, in place of the ones it has. Cost must meet every rule
            that applies to it. An empty list removes them all. At most 20, whose keys, allowed values and account IDs take
            up at most 32 KiB together.
    """

    rules: list[TagPolicyRuleRequest]

    def to_dict(self) -> dict[str, Any]:
        rules = []
        for rules_item_data in self.rules:
            rules_item = sent_object("rules_item_data", rules_item_data)

            rules.append(rules_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rules": rules,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tag_policy_rule_request import TagPolicyRuleRequest

        d = dict(src_dict)
        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = TagPolicyRuleRequest.from_dict(rules_item_data)

            rules.append(rules_item)

        set_tag_policy_request = cls(
            rules=rules,
        )

        return set_tag_policy_request
