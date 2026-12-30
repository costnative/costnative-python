from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="TagPolicyAllowedValues")


@_attrs_define
class TagPolicyAllowedValues:
    """
    Attributes:
        tag_key (str): The required tag key.
        values (list[str] | None): The values the key takes, as the provider writes them and in the order they were
            written. Null when the key is restricted and this token may not read its values. A policy sent back with that
            null keeps them.
    """

    tag_key: str
    values: list[str] | None

    def to_dict(self) -> dict[str, Any]:
        tag_key = self.tag_key

        values: list[str] | None
        if isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tagKey": tag_key,
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        tag_key = d.pop("tagKey")

        def _parse_values(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        values = _parse_values(d.pop("values"))

        tag_policy_allowed_values = cls(
            tag_key=tag_key,
            values=values,
        )

        return tag_policy_allowed_values
