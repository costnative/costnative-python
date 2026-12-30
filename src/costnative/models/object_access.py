from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.object_grant_entry import ObjectGrantEntry


T = TypeVar("T", bound="ObjectAccess")


@_attrs_define
class ObjectAccess:
    """
    Attributes:
        workspace_id (str): The workspace the object belongs to.
        is_restricted (bool): Whether only those it is shared with, the organization's Owners and its service tokens can
            open it.
        grants (list[ObjectGrantEntry]): Who it is shared with. Their order has no meaning. Empty while everyone in the
            workspace can open it.
    """

    workspace_id: str
    is_restricted: bool
    grants: list[ObjectGrantEntry]

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        is_restricted = self.is_restricted

        grants = []
        for grants_item_data in self.grants:
            grants_item = sent_object("grants_item_data", grants_item_data)

            grants.append(grants_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "isRestricted": is_restricted,
                "grants": grants,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_grant_entry import ObjectGrantEntry

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        is_restricted = d.pop("isRestricted")

        grants = []
        _grants = d.pop("grants")
        for grants_item_data in _grants:
            grants_item = ObjectGrantEntry.from_dict(grants_item_data)

            grants.append(grants_item)

        object_access = cls(
            workspace_id=workspace_id,
            is_restricted=is_restricted,
            grants=grants,
        )

        return object_access
