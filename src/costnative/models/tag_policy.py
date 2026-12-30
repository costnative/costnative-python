from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.tag_policy_rule import TagPolicyRule


T = TypeVar("T", bound="TagPolicy")


@_attrs_define
class TagPolicy:
    """
    Attributes:
        rules (list[TagPolicyRule]): The policy's rules, in the order they were written. Empty when the workspace has no
            policy.
        cost_report_id (None | str): The cost report that lists the cost breaking the policy by account, created with
            the first rules. One that was deleted is created again when rules are next saved. Null when there is none this
            token may read.
        updated_at (datetime.datetime | None): When the policy was last saved. Null when it never was.
    """

    rules: list[TagPolicyRule]
    cost_report_id: None | str
    updated_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        rules = []
        for rules_item_data in self.rules:
            rules_item = sent_object("rules_item_data", rules_item_data)

            rules.append(rules_item)

        cost_report_id: None | str
        cost_report_id = self.cost_report_id

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rules": rules,
                "costReportId": cost_report_id,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tag_policy_rule import TagPolicyRule

        d = dict(src_dict)
        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = TagPolicyRule.from_dict(rules_item_data)

            rules.append(rules_item)

        def _parse_cost_report_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        tag_policy = cls(
            rules=rules,
            cost_report_id=cost_report_id,
            updated_at=updated_at,
        )

        return tag_policy
