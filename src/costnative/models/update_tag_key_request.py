from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.tag_key_visibility import TagKeyVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTagKeyRequest")


@_attrs_define
class UpdateTagKeyRequest:
    """
    Attributes:
        visibility (TagKeyVisibility | str | Unset): Where the key stands in the menus to filter and group by: `shown`,
            `preferred` to list it first, or `hidden` to leave it out. Left out, it stays as it is.
        is_restricted (bool | Unset): Whether only those who may manage tag keys (`manageTagKeys`) can list the key and
            read cost by it. Left out, it stays as it is.
    """

    visibility: TagKeyVisibility | str | Unset = UNSET
    is_restricted: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        visibility = self.visibility

        is_restricted = self.is_restricted

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if is_restricted is not UNSET:
            field_dict["isRestricted"] = is_restricted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        visibility = d.pop("visibility", UNSET)

        is_restricted = d.pop("isRestricted", UNSET)

        update_tag_key_request = cls(
            visibility=visibility,
            is_restricted=is_restricted,
        )

        return update_tag_key_request
