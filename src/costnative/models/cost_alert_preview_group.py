from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostAlertPreviewGroup")


@_attrs_define
class CostAlertPreviewGroup:
    """
    Attributes:
        value (str): The value of the grouping, which each day's `groups` name it by.
        name (str): The value's name for a person to read, such as an account's name. The same as `value` when it has
            none.
    """

    value: str
    name: str

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value")

        name = d.pop("name")

        cost_alert_preview_group = cls(
            value=value,
            name=name,
        )

        return cost_alert_preview_group
