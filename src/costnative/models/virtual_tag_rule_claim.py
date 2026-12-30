from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="VirtualTagRuleClaim")


@_attrs_define
class VirtualTagRuleClaim:
    """
    Attributes:
        rule_index (int | None): The place in `rules` of the earlier rule, counted from 0. Null for the tag keys, which
            are read before any rule.
        cost (str): The part of the matched cost that it takes.
    """

    rule_index: int | None
    cost: str

    def to_dict(self) -> dict[str, Any]:
        rule_index: int | None
        rule_index = self.rule_index

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "ruleIndex": rule_index,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_rule_index(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rule_index = _parse_rule_index(d.pop("ruleIndex"))

        cost = d.pop("cost")

        virtual_tag_rule_claim = cls(
            rule_index=rule_index,
            cost=cost,
        )

        return virtual_tag_rule_claim
