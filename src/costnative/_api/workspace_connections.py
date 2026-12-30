"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_workspace_connection_request import (
    CreateWorkspaceConnectionRequest,
)
from ..models.update_workspace_connection_request import (
    UpdateWorkspaceConnectionRequest,
)
from ..models.workspace_connection import WorkspaceConnection
from ..models.workspace_connection_page import WorkspaceConnectionPage
from ..types import UNSET, Unset

_CREATE: Operation[WorkspaceConnection] = Operation(
    "workspace_connections.create",
    "POST",
    "/v1/workspace-connections",
    {201: WorkspaceConnection.from_dict},
    idempotent=True,
)
_DELETE: Operation[None] = Operation(
    "workspace_connections.delete",
    "DELETE",
    "/v1/workspace-connections/{workspaceConnectionId}",
    {},
)
_GET: Operation[WorkspaceConnection] = Operation(
    "workspace_connections.get",
    "GET",
    "/v1/workspace-connections/{workspaceConnectionId}",
    {200: WorkspaceConnection.from_dict},
)
_LIST: Operation[WorkspaceConnectionPage] = Operation(
    "workspace_connections.list",
    "GET",
    "/v1/workspace-connections",
    {200: WorkspaceConnectionPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[WorkspaceConnection] = Operation(
    "workspace_connections.update",
    "PATCH",
    "/v1/workspace-connections/{workspaceConnectionId}",
    {200: WorkspaceConnection.from_dict},
)


class WorkspaceConnectionsResource(Resource):
    """The operations of ``client.workspace_connections``."""

    def create(
        self,
        *,
        connection_id: str,
        workspace_id: str | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Create workspace connection.

        Enables a connection in a workspace, for all its accounts or for the accounts listed. One connection
        can be enabled in several workspaces, each for its own accounts. Which accounts a workspace reads is
        the organization's to decide, so a workspace token cannot enable one. One the workspace already has is
        refused with 409. Needs an organization token with `addWorkspaceConnection` for every request,
        `manageConnections` for every request, and `removeWorkspaceConnection` to add the connection switched
        off.

        It sends `POST /v1/workspace-connections`.

        Args:
            connection_id: The connection to add. A workspace has each connection once.
            workspace_id: The workspace to add the connection to. Left out, it is the client's `workspace_id`.
            account_ids: The connection's accounts the workspace reads, by the provider's own IDs, such as AWS
                account numbers or Azure subscription IDs. Null or left out, the workspace reads the whole
                connection, accounts found later included. One not found in the connection yet is refused, a
                repeated one is kept once, and an empty list is refused. At most 1000, each of at most 100
                characters.
            is_enabled: Whether the workspace reads the connection's cost. `false` adds the connection
                switched off. Left out, it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateWorkspaceConnectionRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                connection_id=connection_id,
                account_ids=account_ids,
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        workspace_connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete workspace connection.

        Stops a workspace reading a connection. The connection and its cost stay; other workspaces that enable
        it are unaffected. Needs a token with `removeWorkspaceConnection` on the workspace.

        It sends `DELETE /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(workspace_connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        workspace_connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Get workspace connection.

        Returns one connection enabled in a workspace and the accounts it reads. Needs a token with
        `viewWorkspace` on the workspace.

        It sends `GET /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(workspace_connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[WorkspaceConnection, WorkspaceConnectionPage]:
        """List workspace connections.

        Returns the connections enabled in a workspace and the accounts it reads of each, the oldest
        connection first. Needs a token with `viewWorkspace` on the workspace.

        It sends `GET /v1/workspace-connections`.

        Args:
            workspace_id: The workspace whose connections are listed. Left out, it is the client's
                `workspace_id`.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        workspace_connection_id: str,
        *,
        is_enabled: bool | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Update workspace connection.

        Changes the fields the body names. A field left out keeps its value, and a null accountIds reads the
        whole connection. Which accounts and connections a workspace reads is the organization's to decide, so
        a workspace token cannot choose a link's accounts or turn a switched-off link back on. Needs a token
        with `addWorkspaceConnection` on the workspace unless the request only turns the link off, and
        `removeWorkspaceConnection` to turn it off. It also needs an organization token with
        `manageConnections` to send `account_ids` or turn a switched-off link back on.

        It sends `PATCH /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            is_enabled: Whether the workspace reads the connection's cost. Left out, it stays as it is.
            account_ids: The accounts the workspace reads, in place of the ones it reads now, by the
                provider's own IDs, such as AWS account numbers or Azure subscription IDs. Null reads the
                whole connection, accounts found later included. One not found in the connection yet is
                refused, a repeated one is kept once, and an empty list is refused. Left out, they stay as
                they are. At most 1000, each of at most 100 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(workspace_connection_id,),
            json=UpdateWorkspaceConnectionRequest(
                is_enabled=is_enabled, account_ids=account_ids
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncWorkspaceConnectionsResource(AsyncResource):
    """The operations of ``client.workspace_connections``."""

    async def create(
        self,
        *,
        connection_id: str,
        workspace_id: str | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Create workspace connection.

        Enables a connection in a workspace, for all its accounts or for the accounts listed. One connection
        can be enabled in several workspaces, each for its own accounts. Which accounts a workspace reads is
        the organization's to decide, so a workspace token cannot enable one. One the workspace already has is
        refused with 409. Needs an organization token with `addWorkspaceConnection` for every request,
        `manageConnections` for every request, and `removeWorkspaceConnection` to add the connection switched
        off.

        It sends `POST /v1/workspace-connections`.

        Args:
            connection_id: The connection to add. A workspace has each connection once.
            workspace_id: The workspace to add the connection to. Left out, it is the client's `workspace_id`.
            account_ids: The connection's accounts the workspace reads, by the provider's own IDs, such as AWS
                account numbers or Azure subscription IDs. Null or left out, the workspace reads the whole
                connection, accounts found later included. One not found in the connection yet is refused, a
                repeated one is kept once, and an empty list is refused. At most 1000, each of at most 100
                characters.
            is_enabled: Whether the workspace reads the connection's cost. `false` adds the connection
                switched off. Left out, it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateWorkspaceConnectionRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                connection_id=connection_id,
                account_ids=account_ids,
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        workspace_connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete workspace connection.

        Stops a workspace reading a connection. The connection and its cost stay; other workspaces that enable
        it are unaffected. Needs a token with `removeWorkspaceConnection` on the workspace.

        It sends `DELETE /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(workspace_connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        workspace_connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Get workspace connection.

        Returns one connection enabled in a workspace and the accounts it reads. Needs a token with
        `viewWorkspace` on the workspace.

        It sends `GET /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(workspace_connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[WorkspaceConnection, WorkspaceConnectionPage]:
        """List workspace connections.

        Returns the connections enabled in a workspace and the accounts it reads of each, the oldest
        connection first. Needs a token with `viewWorkspace` on the workspace.

        It sends `GET /v1/workspace-connections`.

        Args:
            workspace_id: The workspace whose connections are listed. Left out, it is the client's
                `workspace_id`.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        workspace_connection_id: str,
        *,
        is_enabled: bool | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> WorkspaceConnection:
        """Update workspace connection.

        Changes the fields the body names. A field left out keeps its value, and a null accountIds reads the
        whole connection. Which accounts and connections a workspace reads is the organization's to decide, so
        a workspace token cannot choose a link's accounts or turn a switched-off link back on. Needs a token
        with `addWorkspaceConnection` on the workspace unless the request only turns the link off, and
        `removeWorkspaceConnection` to turn it off. It also needs an organization token with
        `manageConnections` to send `account_ids` or turn a switched-off link back on.

        It sends `PATCH /v1/workspace-connections/{workspaceConnectionId}`.

        Args:
            workspace_connection_id: The workspace connection's ID.
            is_enabled: Whether the workspace reads the connection's cost. Left out, it stays as it is.
            account_ids: The accounts the workspace reads, in place of the ones it reads now, by the
                provider's own IDs, such as AWS account numbers or Azure subscription IDs. Null reads the
                whole connection, accounts found later included. One not found in the connection yet is
                refused, a repeated one is kept once, and an empty list is refused. Left out, they stay as
                they are. At most 1000, each of at most 100 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(workspace_connection_id,),
            json=UpdateWorkspaceConnectionRequest(
                is_enabled=is_enabled, account_ids=account_ids
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
