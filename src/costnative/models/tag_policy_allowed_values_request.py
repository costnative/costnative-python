from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TagPolicyAllowedValuesRequest")


@_attrs_define
class TagPolicyAllowedValuesRequest:
    """
    Attributes:
        tag_key (str): One of the rule's required tag keys, written exactly as there.
        values (list[str] | None | Unset): The values the key takes, compared as the provider wrote them, so `Prod` is
            not `prod`. From 1 to 50, each named once and of at most 256 characters, and at most 500 in one policy. Null
            only for a restricted key whose values the token may not read: it keeps the values the rule has.
    """

    tag_key: str
    values: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        tag_key = self.tag_key

        values: list[str] | None | Unset
        if isinstance(self.values, Unset):
            values = UNSET
        elif isinstance(self.values, list):
            values = self.values

        else:
            values = self.values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "tagKey": tag_key,
            }
        )
        if values is not UNSET:
            field_dict["values"] = values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        tag_key = d.pop("tagKey")

        def _parse_values(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                values_type_0 = cast(list[str], data)

                return values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        values = _parse_values(d.pop("values", UNSET))

        tag_policy_allowed_values_request = cls(
            tag_key=tag_key,
            values=values,
        )

        return tag_policy_allowed_values_request
