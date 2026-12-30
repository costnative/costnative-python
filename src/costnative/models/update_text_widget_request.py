from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTextWidgetRequest")


@_attrs_define
class UpdateTextWidgetRequest:
    """
    Attributes:
        content (str | Unset): The words, which may use Markdown emphasis. Left out, they stay as they are. At most
            10,000 characters, and at most 20,000 in all text widgets of the dashboard together.
    """

    content: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if content is not UNSET:
            field_dict["content"] = content

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content = d.pop("content", UNSET)

        update_text_widget_request = cls(
            content=content,
        )

        return update_text_widget_request
