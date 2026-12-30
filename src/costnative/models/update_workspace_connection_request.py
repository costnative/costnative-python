from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWorkspaceConnectionRequest")


@_attrs_define
class UpdateWorkspaceConnectionRequest:
    """
    Attributes:
        is_enabled (bool | Unset): Whether the workspace reads the connection's cost. Left out, it stays as it is.
        account_ids (list[str] | None | Unset): The accounts the workspace reads, in place of the ones it reads now, by
            the provider's own IDs, such as AWS account numbers or Azure subscription IDs. Null reads the whole connection,
            accounts found later included. One not found in the connection yet is refused, a repeated one is kept once, and
            an empty list is refused. Left out, they stay as they are. At most 1000, each of at most 100 characters.
    """

    is_enabled: bool | Unset = UNSET
    account_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        is_enabled = self.is_enabled

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        is_enabled = d.pop("isEnabled", UNSET)

        def _parse_account_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        update_workspace_connection_request = cls(
            is_enabled=is_enabled,
            account_ids=account_ids,
        )

        return update_workspace_connection_request
