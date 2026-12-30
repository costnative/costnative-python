from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSavingsFindingRequest")


@_attrs_define
class UpdateSavingsFindingRequest:
    """
    Attributes:
        owner_name (None | str | Unset): Who answers for the savings finding, in your own words, such as a person or a
            team. Not the finding's own `accountId`. Null takes back the owner a member assigned. Left out, it stays as it
            is. Spaces around it are dropped, and it cannot be blank. At most 200 characters.
    """

    owner_name: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        owner_name: None | str | Unset
        if isinstance(self.owner_name, Unset):
            owner_name = UNSET
        else:
            owner_name = self.owner_name

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if owner_name is not UNSET:
            field_dict["ownerName"] = owner_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_owner_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_name = _parse_owner_name(d.pop("ownerName", UNSET))

        update_savings_finding_request = cls(
            owner_name=owner_name,
        )

        return update_savings_finding_request
