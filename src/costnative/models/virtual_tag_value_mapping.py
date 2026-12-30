from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="VirtualTagValueMapping")


@_attrs_define
class VirtualTagValueMapping:
    """
    Attributes:
        spellings (list[str]): The values that read as one, in lower case.
        value (str): The value they read as.
    """

    spellings: list[str]
    value: str

    def to_dict(self) -> dict[str, Any]:
        spellings = self.spellings

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spellings": spellings,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        spellings = cast(list[str], d.pop("spellings"))

        value = d.pop("value")

        virtual_tag_value_mapping = cls(
            spellings=spellings,
            value=value,
        )

        return virtual_tag_value_mapping
