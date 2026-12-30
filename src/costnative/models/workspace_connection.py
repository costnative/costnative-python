from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="WorkspaceConnection")


@_attrs_define
class WorkspaceConnection:
    """
    Attributes:
        id (str): The ID of the connection's place in this workspace, which the workspace connection requests take. Not
            the connection's own ID.
        workspace_id (str): The workspace the connection is added to.
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        is_enabled (bool): Whether the workspace reads the connection's cost. Off, none of it counts in the workspace.
        account_ids (list[str] | None): The accounts the workspace reads, by the provider's own IDs. In the order of the
            IDs. Null when it reads the whole connection, and never empty.
        created_at (datetime.datetime): When the connection was added to the workspace.
    """

    id: str
    workspace_id: str
    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    is_enabled: bool
    account_ids: list[str] | None
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        is_enabled = self.is_enabled

        account_ids: list[str] | None
        if isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        created_at = sent_instant("created_at", self.created_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "isEnabled": is_enabled,
                "accountIds": account_ids,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        is_enabled = d.pop("isEnabled")

        def _parse_account_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        account_ids = _parse_account_ids(d.pop("accountIds"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        workspace_connection = cls(
            id=id,
            workspace_id=workspace_id,
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            is_enabled=is_enabled,
            account_ids=account_ids,
            created_at=created_at,
        )

        return workspace_connection
