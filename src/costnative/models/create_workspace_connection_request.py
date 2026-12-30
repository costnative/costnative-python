from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateWorkspaceConnectionRequest")


@_attrs_define
class CreateWorkspaceConnectionRequest:
    """
    Attributes:
        workspace_id (str): The workspace to add the connection to.
        connection_id (str): The connection to add. A workspace has each connection once.
        account_ids (list[str] | None | Unset): The connection's accounts the workspace reads, by the provider's own
            IDs, such as AWS account numbers or Azure subscription IDs. Null or left out, the workspace reads the whole
            connection, accounts found later included. One not found in the connection yet is refused, a repeated one is
            kept once, and an empty list is refused. At most 1000, each of at most 100 characters.
        is_enabled (bool | Unset): Whether the workspace reads the connection's cost. `false` adds the connection
            switched off. Left out, it is `true`. Default: True.
    """

    workspace_id: str
    connection_id: str
    account_ids: list[str] | None | Unset = UNSET
    is_enabled: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        connection_id = self.connection_id

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "connectionId": connection_id,
            }
        )
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        connection_id = d.pop("connectionId")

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

        is_enabled = d.pop("isEnabled", UNSET)

        create_workspace_connection_request = cls(
            workspace_id=workspace_id,
            connection_id=connection_id,
            account_ids=account_ids,
            is_enabled=is_enabled,
        )

        return create_workspace_connection_request
