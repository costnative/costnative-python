from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="LookupTableColumn")


@_attrs_define
class LookupTableColumn:
    """
    Attributes:
        name (str): The column's name.
        default_value (str): The value a cost line takes when no entry or pattern gives it one, or when the table's
            `filter` leaves it out. It can be empty.
        prefer_tag_key (None | str): A tag key whose value on a cost line comes before any entry, pattern or default.
            Null when the column reads no tag.
    """

    name: str
    default_value: str
    prefer_tag_key: None | str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        default_value = self.default_value

        prefer_tag_key: None | str
        prefer_tag_key = self.prefer_tag_key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "defaultValue": default_value,
                "preferTagKey": prefer_tag_key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        default_value = d.pop("defaultValue")

        def _parse_prefer_tag_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prefer_tag_key = _parse_prefer_tag_key(d.pop("preferTagKey"))

        lookup_table_column = cls(
            name=name,
            default_value=default_value,
            prefer_tag_key=prefer_tag_key,
        )

        return lookup_table_column
