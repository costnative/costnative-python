"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_saved_filter_request import CreateSavedFilterRequest
from ..models.saved_filter import SavedFilter
from ..models.saved_filter_page import SavedFilterPage
from ..models.update_saved_filter_request import UpdateSavedFilterRequest
from ..types import UNSET, Unset

_CREATE: Operation[SavedFilter] = Operation(
    "saved_filters.create",
    "POST",
    "/v1/saved-filters",
    {201: SavedFilter.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "saved_filters.delete", "DELETE", "/v1/saved-filters/{savedFilterId}", {}
)
_GET: Operation[SavedFilter] = Operation(
    "saved_filters.get",
    "GET",
    "/v1/saved-filters/{savedFilterId}",
    {200: SavedFilter.from_dict},
    versioned=True,
)
_LIST: Operation[SavedFilterPage] = Operation(
    "saved_filters.list",
    "GET",
    "/v1/saved-filters",
    {200: SavedFilterPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[SavedFilter] = Operation(
    "saved_filters.update",
    "PATCH",
    "/v1/saved-filters/{savedFilterId}",
    {200: SavedFilter.from_dict},
    versioned=True,
)


class SavedFiltersResource(Resource):
    """The operations of ``client.saved_filters``."""

    def create(
        self,
        *,
        name: str,
        filter_: str,
        workspace_id: str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Create saved filter.

        Creates a reusable filter configuration. Needs a token with `createSavedFilter` on the workspace.

        It sends `POST /v1/saved-filters`.

        Args:
            name: The saved filter's name. At most 200 characters.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document.
            workspace_id: The workspace to create the saved filter in. Left out, it is the client's
                `workspace_id`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateSavedFilterRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                filter_=filter_,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        saved_filter_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete saved filter.

        Deletes a saved filter. Refused with 409 in_use, naming them, while cost reports, cost alerts,
        dashboards, folders or teams use it. Needs a token with `deleteSavedFilter` on the workspace.

        It sends `DELETE /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(saved_filter_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        saved_filter_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Get saved filter.

        Returns a specific saved filter. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(saved_filter_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[SavedFilter, SavedFilterPage]:
        """List saved filters.

        Returns all saved filters for a workspace, by name. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/saved-filters`.

        Args:
            workspace_id: The workspace whose saved filters are listed. Left out, it is the client's
                `workspace_id`.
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
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        saved_filter_id: str,
        *,
        name: str | Unset = UNSET,
        filter_: str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Update saved filter.

        Changes the fields the body names. A field left out keeps its value, and null is refused on each. A
        share link shows its report or dashboard through the filters saved on it, so changing one a live link
        reads through reads cost. Needs a token with `updateSavedFilter` on the workspace. It also needs
        `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            name: The saved filter's name. Left out, it stays as it is. At most 200 characters.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(saved_filter_id,),
            json=UpdateSavedFilterRequest(name=name, filter_=filter_).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncSavedFiltersResource(AsyncResource):
    """The operations of ``client.saved_filters``."""

    async def create(
        self,
        *,
        name: str,
        filter_: str,
        workspace_id: str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Create saved filter.

        Creates a reusable filter configuration. Needs a token with `createSavedFilter` on the workspace.

        It sends `POST /v1/saved-filters`.

        Args:
            name: The saved filter's name. At most 200 characters.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document.
            workspace_id: The workspace to create the saved filter in. Left out, it is the client's
                `workspace_id`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateSavedFilterRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                filter_=filter_,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        saved_filter_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete saved filter.

        Deletes a saved filter. Refused with 409 in_use, naming them, while cost reports, cost alerts,
        dashboards, folders or teams use it. Needs a token with `deleteSavedFilter` on the workspace.

        It sends `DELETE /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(saved_filter_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        saved_filter_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Get saved filter.

        Returns a specific saved filter. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(saved_filter_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[SavedFilter, SavedFilterPage]:
        """List saved filters.

        Returns all saved filters for a workspace, by name. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/saved-filters`.

        Args:
            workspace_id: The workspace whose saved filters are listed. Left out, it is the client's
                `workspace_id`.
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
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        saved_filter_id: str,
        *,
        name: str | Unset = UNSET,
        filter_: str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavedFilter:
        """Update saved filter.

        Changes the fields the body names. A field left out keeps its value, and null is refused on each. A
        share link shows its report or dashboard through the filters saved on it, so changing one a live link
        reads through reads cost. Needs a token with `updateSavedFilter` on the workspace. It also needs
        `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/saved-filters/{savedFilterId}`.

        Args:
            saved_filter_id: The saved filter's ID.
            name: The saved filter's name. Left out, it stays as it is. At most 200 characters.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(saved_filter_id,),
            json=UpdateSavedFilterRequest(name=name, filter_=filter_).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
