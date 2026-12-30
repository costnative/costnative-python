from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.recorded_month_restatement import RecordedMonthRestatement
    from ..models.recorded_month_rule_change import RecordedMonthRuleChange


T = TypeVar("T", bound="RecordedMonthLaterChanges")


@_attrs_define
class RecordedMonthLaterChanges:
    """
    Attributes:
        restatements (list[RecordedMonthRestatement]): The connections whose provider has restated the month since.
        rule_changes (list[RecordedMonthRuleChange]): The workspace's allocation rules, segments and virtual tags and
            the cost adjustments that were created, changed or deleted since and change the month.
        is_definition_changed (bool): Whether the report's filter, grouping or settings differ from those it was
            recorded with.
    """

    restatements: list[RecordedMonthRestatement]
    rule_changes: list[RecordedMonthRuleChange]
    is_definition_changed: bool

    def to_dict(self) -> dict[str, Any]:
        restatements = []
        for restatements_item_data in self.restatements:
            restatements_item = sent_object(
                "restatements_item_data", restatements_item_data
            )

            restatements.append(restatements_item)

        rule_changes = []
        for rule_changes_item_data in self.rule_changes:
            rule_changes_item = sent_object(
                "rule_changes_item_data", rule_changes_item_data
            )

            rule_changes.append(rule_changes_item)

        is_definition_changed = self.is_definition_changed

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "restatements": restatements,
                "ruleChanges": rule_changes,
                "isDefinitionChanged": is_definition_changed,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.recorded_month_restatement import RecordedMonthRestatement
        from ..models.recorded_month_rule_change import RecordedMonthRuleChange

        d = dict(src_dict)
        restatements = []
        _restatements = d.pop("restatements")
        for restatements_item_data in _restatements:
            restatements_item = RecordedMonthRestatement.from_dict(
                restatements_item_data
            )

            restatements.append(restatements_item)

        rule_changes = []
        _rule_changes = d.pop("ruleChanges")
        for rule_changes_item_data in _rule_changes:
            rule_changes_item = RecordedMonthRuleChange.from_dict(
                rule_changes_item_data
            )

            rule_changes.append(rule_changes_item)

        is_definition_changed = d.pop("isDefinitionChanged")

        recorded_month_later_changes = cls(
            restatements=restatements,
            rule_changes=rule_changes,
            is_definition_changed=is_definition_changed,
        )

        return recorded_month_later_changes
