from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWidgetPositionRequest")


@_attrs_define
class UpdateWidgetPositionRequest:
    """
    Attributes:
        x (int | Unset): The column of the widget's left edge, counted from 0 on a grid of 12 columns. `x` and `width`
            together are at most 12, with the one left out counted as it is. Left out, it stays as it is.
        y (int | Unset): The row of the widget's top edge, counted from 0. Left out, it stays as it is.
        width (int | Unset): How many of the grid's 12 columns the widget spans. Left out, it stays as it is. From 1 to
            12.
        height (int | Unset): How many rows the widget spans. Left out, it stays as it is. At least 1.
    """

    x: int | Unset = UNSET
    y: int | Unset = UNSET
    width: int | Unset = UNSET
    height: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        x = self.x

        y = self.y

        width = self.width

        height = self.height

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if x is not UNSET:
            field_dict["x"] = x
        if y is not UNSET:
            field_dict["y"] = y
        if width is not UNSET:
            field_dict["width"] = width
        if height is not UNSET:
            field_dict["height"] = height

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        x = d.pop("x", UNSET)

        y = d.pop("y", UNSET)

        width = d.pop("width", UNSET)

        height = d.pop("height", UNSET)

        update_widget_position_request = cls(
            x=x,
            y=y,
            width=width,
            height=height,
        )

        return update_widget_position_request
