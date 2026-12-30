from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.object_grant_entry import ObjectGrantEntry


T = TypeVar("T", bound="SetObjectAccessRequest")


@_attrs_define
class SetObjectAccessRequest:
    """
    Attributes:
        is_restricted (bool): Whether only those the object is shared with, the organization's Owners and its service
            tokens can open it. A restricted folder restricts everything in it too.
        grants (list[ObjectGrantEntry] | None | Unset): Who the object is shared with, in place of everyone it was
            shared with before. Required when `is_restricted` is `true`, where the grants of a member's token include that
            member at `canManage`. Left out or empty when it is `false`. At most 100.
    """

    is_restricted: bool
    grants: list[ObjectGrantEntry] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_restricted = self.is_restricted

        grants: list[dict[str, Any]] | None | Unset
        if isinstance(self.grants, Unset):
            grants = UNSET
        elif isinstance(self.grants, list):
            grants = []
            for grants_type_0_item_data in self.grants:
                grants_type_0_item = sent_object(
                    "grants_type_0_item_data", grants_type_0_item_data
                )

                grants.append(grants_type_0_item)

        else:
            grants = self.grants

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "isRestricted": is_restricted,
            }
        )
        if grants is not UNSET:
            field_dict["grants"] = grants

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.object_grant_entry import ObjectGrantEntry

        d = dict(src_dict)
        is_restricted = d.pop("isRestricted")

        def _parse_grants(data: object) -> list[ObjectGrantEntry] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                grants_type_0 = []
                _grants_type_0 = data
                for grants_type_0_item_data in _grants_type_0:
                    grants_type_0_item = ObjectGrantEntry.from_dict(
                        grants_type_0_item_data
                    )

                    grants_type_0.append(grants_type_0_item)

                return grants_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ObjectGrantEntry] | None | Unset, data)

        grants = _parse_grants(d.pop("grants", UNSET))

        set_object_access_request = cls(
            is_restricted=is_restricted,
            grants=grants,
        )

        return set_object_access_request
