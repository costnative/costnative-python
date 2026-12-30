from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="WidgetPosition")


@_attrs_define
class WidgetPosition:
    """
    Attributes:
        x (int): The column of the widget's left edge, counted from 0 on a grid of 12 columns.
        y (int): The row of the widget's top edge, counted from 0.
        width (int): How many of the grid's 12 columns the widget spans.
        height (int): How many rows the widget spans.
    """

    x: int
    y: int
    width: int
    height: int

    def to_dict(self) -> dict[str, Any]:
        x = self.x

        y = self.y

        width = self.width

        height = self.height

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "x": x,
                "y": y,
                "width": width,
                "height": height,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        x = d.pop("x")

        y = d.pop("y")

        width = d.pop("width")

        height = d.pop("height")

        widget_position = cls(
            x=x,
            y=y,
            width=width,
            height=height,
        )

        return widget_position
