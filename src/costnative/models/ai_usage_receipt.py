from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AiUsageReceipt")


@_attrs_define
class AiUsageReceipt:
    """
    Attributes:
        counted_item_count (int): The items in the workspace's daily sums. A request sent twice counts once and answers
            the same.
        too_old_item_count (int): Items more than seven days old.
        too_far_ahead_item_count (int): Items dated more than a day ahead.
        past_day_limit_item_count (int): Items of a day the organization has already sent its most usage for.
    """

    counted_item_count: int
    too_old_item_count: int
    too_far_ahead_item_count: int
    past_day_limit_item_count: int

    def to_dict(self) -> dict[str, Any]:
        counted_item_count = self.counted_item_count

        too_old_item_count = self.too_old_item_count

        too_far_ahead_item_count = self.too_far_ahead_item_count

        past_day_limit_item_count = self.past_day_limit_item_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "countedItemCount": counted_item_count,
                "tooOldItemCount": too_old_item_count,
                "tooFarAheadItemCount": too_far_ahead_item_count,
                "pastDayLimitItemCount": past_day_limit_item_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        counted_item_count = d.pop("countedItemCount")

        too_old_item_count = d.pop("tooOldItemCount")

        too_far_ahead_item_count = d.pop("tooFarAheadItemCount")

        past_day_limit_item_count = d.pop("pastDayLimitItemCount")

        ai_usage_receipt = cls(
            counted_item_count=counted_item_count,
            too_old_item_count=too_old_item_count,
            too_far_ahead_item_count=too_far_ahead_item_count,
            past_day_limit_item_count=past_day_limit_item_count,
        )

        return ai_usage_receipt
