from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="LookupTableColumnRequest")


@_attrs_define
class LookupTableColumnRequest:
    """
    Attributes:
        name (str): The column's name, such as `team`. Spaces around it are removed, and no two columns of a table may
            differ only by case. The names `key`, `valid_from` and `valid_until` are refused, because they head a table's
            own columns in a CSV file. At most 64 characters.
        default_value (str): The value a cost line takes when no entry or pattern gives it one, or when the table's
            `filter` leaves it out. It can be empty. At most 256 characters.
        prefer_tag_key (None | str | Unset): A tag key whose value on a cost line comes before any entry, pattern or
            default. Left out, the column reads no tag. At most 142 characters.
    """

    name: str
    default_value: str
    prefer_tag_key: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        default_value = self.default_value

        prefer_tag_key: None | str | Unset
        if isinstance(self.prefer_tag_key, Unset):
            prefer_tag_key = UNSET
        else:
            prefer_tag_key = self.prefer_tag_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "defaultValue": default_value,
            }
        )
        if prefer_tag_key is not UNSET:
            field_dict["preferTagKey"] = prefer_tag_key

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        default_value = d.pop("defaultValue")

        def _parse_prefer_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        prefer_tag_key = _parse_prefer_tag_key(d.pop("preferTagKey", UNSET))

        lookup_table_column_request = cls(
            name=name,
            default_value=default_value,
            prefer_tag_key=prefer_tag_key,
        )

        return lookup_table_column_request
