"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.create_folder_request import CreateFolderRequest
from ..models.folder import Folder
from ..models.folder_page import FolderPage
from ..models.object_access import ObjectAccess
from ..models.object_grant_entry import ObjectGrantEntry
from ..models.set_object_access_request import SetObjectAccessRequest
from ..models.update_folder_request import UpdateFolderRequest
from ..types import UNSET, Unset

_CREATE: Operation[Folder] = Operation(
    "folders.create",
    "POST",
    "/v1/folders",
    {201: Folder.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "folders.delete", "DELETE", "/v1/folders/{folderId}", {}
)
_GET: Operation[Folder] = Operation(
    "folders.get",
    "GET",
    "/v1/folders/{folderId}",
    {200: Folder.from_dict},
    versioned=True,
)
_GET_ACCESS: Operation[ObjectAccess] = Operation(
    "folders.get_access",
    "GET",
    "/v1/folders/{folderId}/access",
    {200: ObjectAccess.from_dict},
)
_LIST: Operation[FolderPage] = Operation(
    "folders.list", "GET", "/v1/folders", {200: FolderPage.from_dict}, largest_page=100
)
_SET_ACCESS: Operation[ObjectAccess] = Operation(
    "folders.set_access",
    "PUT",
    "/v1/folders/{folderId}/access",
    {200: ObjectAccess.from_dict},
)
_UPDATE: Operation[Folder] = Operation(
    "folders.update",
    "PATCH",
    "/v1/folders/{folderId}",
    {200: Folder.from_dict},
    versioned=True,
)


class FoldersResource(Resource):
    """The operations of ``client.folders``."""

    def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Create folder.

        Creates a new folder for organizing reports. Needs a token with `createFolder` on the workspace. It
        also needs `updateFolder` to attach a saved filter.

        It sends `POST /v1/folders`.

        Args:
            name: The folder's name. From 1 to 200 characters.
            workspace_id: The workspace to create the folder in. Left out, it is the client's `workspace_id`.
            parent_folder_id: The folder to create it in. Left out, it is at the top of the workspace. Folders
                nest at most 20 deep.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateFolderRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                parent_folder_id=parent_folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        folder_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete folder.

        Deletes a folder. Its reports, dashboards and subfolders move to its parent folder, or to the top
        level when it has none, out from under its saved filter, so deleting a folder a live share link reads
        through reads cost. A restricted folder has to be empty first. Needs a token with `deleteFolder` on
        the workspace. It also needs `viewCosts` to change what a live share link shows.

        It sends `DELETE /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(folder_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        folder_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Get folder.

        Returns a folder. The folders in it are listed with parentFolderId. Needs a token with
        `viewCostReports` on the workspace.

        It sends `GET /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(folder_id,), timeout=timeout, response_info=response_info
        )

    def get_access(
        self,
        folder_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get folder access.

        Returns whether the folder is restricted and who its grants name. A restricted folder, and every
        report, dashboard and subfolder below it, is reached only by the members, teams or organization a
        grant names, at Can view, Can edit or Can manage, and by the organization's Owners and service tokens;
        an item below it also passes its own restriction, at the lowest right along the path. Needs Can manage
        on the folder. Needs a token with `updateFolder` on the workspace.

        It sends `GET /v1/folders/{folderId}/access`.

        Args:
            folder_id: The folder's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_ACCESS, ids=(folder_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        without_parent_folder: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Folder, FolderPage]:
        """List folders.

        Returns every folder of a workspace at any depth, one entry each, oldest first. parentFolderId says
        where each one sits, so a client builds the tree from it. A folder the token cannot open is left out
        with the folders in it. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/folders`.

        Args:
            workspace_id: The workspace whose folders are listed. Left out, it is the client's `workspace_id`.
            parent_folder_id: Lists only the folders directly in this folder.
            without_parent_folder: Lists only the folders at the top of the workspace, which have no parent.
                Not sent with `parent_folder_id`.
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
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
                    "parentFolderId": parent_folder_id,
                    "withoutParentFolder": without_parent_folder,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def set_access(
        self,
        folder_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set folder access.

        Restricts the folder, and with it every report, dashboard and subfolder below it, to the grants sent,
        replacing every grant it held, or lifts its restriction when `is_restricted` is `false`, which takes
        no grants. The grants of a member's token name that member at `canManage`; without that grant the
        answer is 400 validation_failed, whose errors[0] is object_access_own_grant_missing with the member's
        ID in `userId`, and nothing is changed. Each member and team named must be an active member or a team
        of the organization. Needs Can manage on the folder. A dashboard's share link leaves a report in a
        restricted folder out, so lifting the restriction of one holding a report such a dashboard shows reads
        cost. Needs a token with `updateFolder` on the workspace. It also needs `viewCosts` to change what a
        live share link shows.

        It sends `PUT /v1/folders/{folderId}/access`.

        Args:
            folder_id: The folder's ID.
            is_restricted: Whether only those the object is shared with, the organization's Owners and its
                service tokens can open it. A restricted folder restricts everything in it too.
            grants: Who the object is shared with, in place of everyone it was shared with before. Required
                when `is_restricted` is `true`, where the grants of a member's token include that member at
                `canManage`. Left out or empty when it is `false`. At most 100.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_ACCESS,
            ids=(folder_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        folder_id: str,
        *,
        name: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Update folder.

        Changes the fields the body names. A field left out keeps its value, a null parentFolderId moves the
        folder to the top of the tree and a null savedFilterId detaches its saved filter. A report is read
        through its folders' saved filters, so moving a folder a live share link reads through, or changing
        its filter, reads cost. Needs a token with `updateFolder` on the workspace. It also needs `viewCosts`
        to change what a live share link shows.

        It sends `PATCH /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            name: The folder's name. Left out, it stays as it is. From 1 to 200 characters.
            parent_folder_id: The folder to move it into. Null moves it to the top of the workspace. Left out,
                it stays as it is. The folder itself, one below it, and one that would nest it past 20 deep
                are refused.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters.
                Null removes it. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(folder_id,),
            json=UpdateFolderRequest(
                name=name,
                parent_folder_id=parent_folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncFoldersResource(AsyncResource):
    """The operations of ``client.folders``."""

    async def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Create folder.

        Creates a new folder for organizing reports. Needs a token with `createFolder` on the workspace. It
        also needs `updateFolder` to attach a saved filter.

        It sends `POST /v1/folders`.

        Args:
            name: The folder's name. From 1 to 200 characters.
            workspace_id: The workspace to create the folder in. Left out, it is the client's `workspace_id`.
            parent_folder_id: The folder to create it in. Left out, it is at the top of the workspace. Folders
                nest at most 20 deep.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateFolderRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                parent_folder_id=parent_folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        folder_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete folder.

        Deletes a folder. Its reports, dashboards and subfolders move to its parent folder, or to the top
        level when it has none, out from under its saved filter, so deleting a folder a live share link reads
        through reads cost. A restricted folder has to be empty first. Needs a token with `deleteFolder` on
        the workspace. It also needs `viewCosts` to change what a live share link shows.

        It sends `DELETE /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(folder_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        folder_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Get folder.

        Returns a folder. The folders in it are listed with parentFolderId. Needs a token with
        `viewCostReports` on the workspace.

        It sends `GET /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(folder_id,), timeout=timeout, response_info=response_info
        )

    async def get_access(
        self,
        folder_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get folder access.

        Returns whether the folder is restricted and who its grants name. A restricted folder, and every
        report, dashboard and subfolder below it, is reached only by the members, teams or organization a
        grant names, at Can view, Can edit or Can manage, and by the organization's Owners and service tokens;
        an item below it also passes its own restriction, at the lowest right along the path. Needs Can manage
        on the folder. Needs a token with `updateFolder` on the workspace.

        It sends `GET /v1/folders/{folderId}/access`.

        Args:
            folder_id: The folder's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_ACCESS, ids=(folder_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        without_parent_folder: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Folder, FolderPage]:
        """List folders.

        Returns every folder of a workspace at any depth, one entry each, oldest first. parentFolderId says
        where each one sits, so a client builds the tree from it. A folder the token cannot open is left out
        with the folders in it. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/folders`.

        Args:
            workspace_id: The workspace whose folders are listed. Left out, it is the client's `workspace_id`.
            parent_folder_id: Lists only the folders directly in this folder.
            without_parent_folder: Lists only the folders at the top of the workspace, which have no parent.
                Not sent with `parent_folder_id`.
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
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
                    "parentFolderId": parent_folder_id,
                    "withoutParentFolder": without_parent_folder,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def set_access(
        self,
        folder_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set folder access.

        Restricts the folder, and with it every report, dashboard and subfolder below it, to the grants sent,
        replacing every grant it held, or lifts its restriction when `is_restricted` is `false`, which takes
        no grants. The grants of a member's token name that member at `canManage`; without that grant the
        answer is 400 validation_failed, whose errors[0] is object_access_own_grant_missing with the member's
        ID in `userId`, and nothing is changed. Each member and team named must be an active member or a team
        of the organization. Needs Can manage on the folder. A dashboard's share link leaves a report in a
        restricted folder out, so lifting the restriction of one holding a report such a dashboard shows reads
        cost. Needs a token with `updateFolder` on the workspace. It also needs `viewCosts` to change what a
        live share link shows.

        It sends `PUT /v1/folders/{folderId}/access`.

        Args:
            folder_id: The folder's ID.
            is_restricted: Whether only those the object is shared with, the organization's Owners and its
                service tokens can open it. A restricted folder restricts everything in it too.
            grants: Who the object is shared with, in place of everyone it was shared with before. Required
                when `is_restricted` is `true`, where the grants of a member's token include that member at
                `canManage`. Left out or empty when it is `false`. At most 100.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_ACCESS,
            ids=(folder_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        folder_id: str,
        *,
        name: str | Unset = UNSET,
        parent_folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Folder:
        """Update folder.

        Changes the fields the body names. A field left out keeps its value, a null parentFolderId moves the
        folder to the top of the tree and a null savedFilterId detaches its saved filter. A report is read
        through its folders' saved filters, so moving a folder a live share link reads through, or changing
        its filter, reads cost. Needs a token with `updateFolder` on the workspace. It also needs `viewCosts`
        to change what a live share link shows.

        It sends `PATCH /v1/folders/{folderId}`.

        Args:
            folder_id: The folder's ID.
            name: The folder's name. Left out, it stays as it is. From 1 to 200 characters.
            parent_folder_id: The folder to move it into. Null moves it to the top of the workspace. Left out,
                it stays as it is. The folder itself, one below it, and one that would nest it past 20 deep
                are refused.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters.
                Null removes it. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(folder_id,),
            json=UpdateFolderRequest(
                name=name,
                parent_folder_id=parent_folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
