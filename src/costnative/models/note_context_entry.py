from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="NoteContextEntry")


@_attrs_define
class NoteContextEntry:
    """
    Attributes:
        key (str): What the value is, such as `commit`. From 1 to 40 letters, digits or `-_.:/`.
        value (str): The value, such as `3f2a9c1`. From 1 to 200 characters.
    """

    key: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        value = d.pop("value")

        note_context_entry = cls(
            key=key,
            value=value,
        )

        return note_context_entry
