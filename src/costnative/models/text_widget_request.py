from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TextWidgetRequest")


@_attrs_define
class TextWidgetRequest:
    """
    Attributes:
        content (str): The words, which may use Markdown emphasis. At most 10,000 characters, and at most 20,000 in all
            text widgets of the dashboard together.
    """

    content: str

    def to_dict(self) -> dict[str, Any]:
        content = self.content

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "content": content,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        content = d.pop("content")

        text_widget_request = cls(
            content=content,
        )

        return text_widget_request
