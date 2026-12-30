from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.ai_usage_item_request import AiUsageItemRequest


T = TypeVar("T", bound="SendAiUsageRequest")


@_attrs_define
class SendAiUsageRequest:
    """
    Attributes:
        items (list[AiUsageItemRequest]): The usage to add. Required. One refused item refuses them all. At least 1 and
            at most 500.
    """

    items: list[AiUsageItemRequest]

    def to_dict(self) -> dict[str, Any]:
        items = []
        for items_item_data in self.items:
            items_item = sent_object("items_item_data", items_item_data)

            items.append(items_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "items": items,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_usage_item_request import AiUsageItemRequest

        d = dict(src_dict)
        items = []
        _items = d.pop("items")
        for items_item_data in _items:
            items_item = AiUsageItemRequest.from_dict(items_item_data)

            items.append(items_item)

        send_ai_usage_request = cls(
            items=items,
        )

        return send_ai_usage_request
