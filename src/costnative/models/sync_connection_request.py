from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="SyncConnectionRequest")


@_attrs_define
class SyncConnectionRequest:
    """
    Attributes:
        is_full_sync (bool | Unset): Whether to collect all the history your plan reaches back to, as far as the
            provider still holds it, instead of the next days due. Left out, it is `false`.
    """

    is_full_sync: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_full_sync = self.is_full_sync

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_full_sync is not UNSET:
            field_dict["isFullSync"] = is_full_sync

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_full_sync = d.pop("isFullSync", UNSET)

        sync_connection_request = cls(
            is_full_sync=is_full_sync,
        )

        return sync_connection_request
