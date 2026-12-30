from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CommitmentGroup")


@_attrs_define
class CommitmentGroup:
    """
    Attributes:
        value (str): The group's value, such as an account's ID. Empty for cost that names none, such as usage without a
            region.
        name (None | str): The account's name on the bill. Null when it has none, and for every other grouping.
    """

    value: str
    name: None | str

    def to_dict(self) -> dict[str, Any]:
        value = self.value

        name: None | str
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

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        commitment_group = cls(
            value=value,
            name=name,
        )

        return commitment_group
