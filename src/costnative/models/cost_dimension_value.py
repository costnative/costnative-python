from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostDimensionValue")


@_attrs_define
class CostDimensionValue:
    """
    Attributes:
        value (str): The value as a cost filter takes it, such as a service's name or an account's ID.
        name (None | str): The account's name, from its connection or the bill, or the connection's name for
            `connection`. Null when it has none, and for any other dimension.
        cost (None | str): The value's cost over the window, in `meta.currency`. Null when `meta.currency` is.
    """

    value: str
    name: None | str
    cost: None | str

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        name: None | str
        name = self.name

        cost: None | str
        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "name": name,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        value = d.pop("value")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        cost_dimension_value = cls(
            value=value,
            name=name,
            cost=cost,
        )

        return cost_dimension_value
