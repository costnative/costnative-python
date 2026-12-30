from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ProviderFieldCondition")


@_attrs_define
class ProviderFieldCondition:
    """
    Attributes:
        field (str): The name of the other entry.
        values (list[str]): The values of the other entry that need this one.
    """

    field: str
    values: list[str]

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field": field,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        field = d.pop("field")

        values = cast(list[str], d.pop("values"))

        provider_field_condition = cls(
            field=field,
            values=values,
        )

        return provider_field_condition
