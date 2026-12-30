from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="WidgetPositionRequest")


@_attrs_define
class WidgetPositionRequest:
    """
    Attributes:
        width (int): How many of the grid's 12 columns the widget spans. From 1 to 12.
        height (int): How many rows the widget spans. At least 1.
        x (int | Unset): The column of the widget's left edge, counted from 0 on a grid of 12 columns. `x` and `width`
            together are at most 12. Left out, it is `0`. Default: 0.
        y (int | Unset): The row of the widget's top edge, counted from 0. Left out, it is `0`. Default: 0.
    """

    width: int
    height: int
    x: int | Unset = 0
    y: int | Unset = 0

    def to_dict(self) -> dict[str, Any]:
        width = self.width

        height = self.height

        x = self.x

        y = self.y

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "width": width,
                "height": height,
            }
        )
        if x is not UNSET:
            field_dict["x"] = x
        if y is not UNSET:
            field_dict["y"] = y

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        width = d.pop("width")

        height = d.pop("height")

        x = d.pop("x", UNSET)

        y = d.pop("y", UNSET)

        widget_position_request = cls(
            width=width,
            height=height,
            x=x,
            y=y,
        )

        return widget_position_request
