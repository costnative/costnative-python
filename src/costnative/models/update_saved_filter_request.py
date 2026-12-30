from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateSavedFilterRequest")


@_attrs_define
class UpdateSavedFilterRequest:
    """
    Attributes:
        name (str | Unset): The saved filter's name. Left out, it stays as it is. At most 200 characters.
        filter_ (str | Unset): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
            document. Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    filter_: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        filter_ = d.pop("filter", UNSET)

        update_saved_filter_request = cls(
            name=name,
            filter_=filter_,
        )

        return update_saved_filter_request
