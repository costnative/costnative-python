from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="UnitCostLabelConditionRequest")


@_attrs_define
class UnitCostLabelConditionRequest:
    """
    Attributes:
        key (str): The label's key, one of the business metric's own in any case, each listed once. Spaces around it are
            dropped. At most 100 characters.
        values (list[str]): The label values that count, any one of them, each listed once. From 1 to 100, each at most
            100 characters. Spaces around a value are dropped.
    """

    key: str
    values: list[str]

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        values = cast(list[str], d.pop("values"))

        unit_cost_label_condition_request = cls(
            key=key,
            values=values,
        )

        return unit_cost_label_condition_request
