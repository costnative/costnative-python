from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.object_access_level import ObjectAccessLevel

if TYPE_CHECKING:
    from ..models.object_grant_principal import ObjectGrantPrincipal


T = TypeVar("T", bound="ObjectGrantEntry")


@_attrs_define
class ObjectGrantEntry:
    """
    Attributes:
        principal (ObjectGrantPrincipal): Who the object is shared with.
        access_level (ObjectAccessLevel | str): What they may do with it: `canView`, `canEdit` or `canManage`.
    """

    principal: ObjectGrantPrincipal
    access_level: ObjectAccessLevel | str

    def to_dict(self) -> dict[str, Any]:
        principal = sent_object("principal", self.principal)

        access_level = self.access_level

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "principal": principal,
                "accessLevel": access_level,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_grant_principal import ObjectGrantPrincipal

        d = dict(src_dict)
        principal = ObjectGrantPrincipal.from_dict(d.pop("principal"))

        access_level = d.pop("accessLevel")

        object_grant_entry = cls(
            principal=principal,
            access_level=access_level,
        )

        return object_grant_entry
