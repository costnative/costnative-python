from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostChangeTreeStep")


@_attrs_define
class CostChangeTreeStep:
    """
    Attributes:
        dimension (str): The dimension of the grouping, as the rows of `GET /v1/costs` name it, such as `serviceName` or
            `tag:team`.
        value (str): The value of the dimension. Empty for cost without one.
        name (None | str): The name of the account, resource, cluster or connection that `value` names. Null when it has
            none, and for any other dimension.
    """

    dimension: str
    value: str
    name: None | str

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension

        value = self.value

        name: None | str
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dimension": dimension,
                "value": value,
                "name": name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        dimension = d.pop("dimension")

        value = d.pop("value")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        cost_change_tree_step = cls(
            dimension=dimension,
            value=value,
            name=name,
        )

        return cost_change_tree_step
