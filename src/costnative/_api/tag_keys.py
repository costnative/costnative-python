"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.provider_key import ProviderKey
from ..models.tag_key import TagKey
from ..models.tag_key_page import TagKeyPage
from ..models.tag_key_visibility import TagKeyVisibility
from ..models.update_tag_key_request import UpdateTagKeyRequest
from ..types import UNSET, Unset

_DELETE: Operation[None] = Operation(
    "tag_keys.delete", "DELETE", "/v1/tag-keys/{tagKeyId}", {}
)
_GET: Operation[TagKey] = Operation(
    "tag_keys.get", "GET", "/v1/tag-keys/{tagKeyId}", {200: TagKey.from_dict}
)
_LIST: Operation[TagKeyPage] = Operation(
    "tag_keys.list",
    "GET",
    "/v1/tag-keys",
    {200: TagKeyPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[TagKey] = Operation(
    "tag_keys.update", "PATCH", "/v1/tag-keys/{tagKeyId}", {200: TagKey.from_dict}
)


class TagKeysResource(Resource):
    """The operations of ``client.tag_keys``."""

    def delete(
        self,
        tag_key_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete tag key.

        Takes a tag key out of the list, with its visibility. No cost changes, and the next import that
        carries the key lists it again as shown. A restricted key is refused with 422 until its restriction is
        lifted, since every reader would see its cost once it is gone. Needs an organization token with
        `manageTagKeys`.

        It sends `DELETE /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE, ids=(tag_key_id,), timeout=timeout, response_info=response_info
        )

    def get(
        self,
        tag_key_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagKey:
        """Get tag key.

        Returns one tag key. A restricted one is 404 to a token without manageTagKeys. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(tag_key_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        providers: builtins.list[ProviderKey | str] | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[TagKey, TagKeyPage]:
        """List tag keys.

        Lists the tag keys the organization's cost carries, the preferred ones first and then by key. Hidden
        ones are listed. Restricted ones are left out for a token without manageTagKeys. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/tag-keys`.

        Args:
            providers: Only the tag keys the cost of one of these providers carries, by the provider's key
                such as `aws`. Repeat the parameter for several. Left out, those of every provider. At most
                109 values.
            search: Lists only the items whose key holds every word of the search, in any order, case ignored.
                A blank search lists every item; one longer than 200 characters is refused.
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
                    "providers": providers,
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
        tag_key_id: str,
        *,
        visibility: TagKeyVisibility | str | Unset = UNSET,
        is_restricted: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagKey:
        """Update tag key.

        Changes where a tag key stands in the console's menus and whether it is restricted, and returns it as
        stored. A field left out keeps its value, and null is refused. A restricted key is grouped by,
        filtered on and listed only for readers holding manageTagKeys; every other reader's cost read through
        it is refused with 403 tag_key_restricted. Needs an organization token with `manageTagKeys`.

        It sends `PATCH /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            visibility: Where the key stands in the menus to filter and group by: `shown`, `preferred` to list
                it first, or `hidden` to leave it out. Left out, it stays as it is.
            is_restricted: Whether only those who may manage tag keys (`manageTagKeys`) can list the key and
                read cost by it. Left out, it stays as it is.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(tag_key_id,),
            json=UpdateTagKeyRequest(
                visibility=visibility, is_restricted=is_restricted
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncTagKeysResource(AsyncResource):
    """The operations of ``client.tag_keys``."""

    async def delete(
        self,
        tag_key_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete tag key.

        Takes a tag key out of the list, with its visibility. No cost changes, and the next import that
        carries the key lists it again as shown. A restricted key is refused with 422 until its restriction is
        lifted, since every reader would see its cost once it is gone. Needs an organization token with
        `manageTagKeys`.

        It sends `DELETE /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE, ids=(tag_key_id,), timeout=timeout, response_info=response_info
        )

    async def get(
        self,
        tag_key_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagKey:
        """Get tag key.

        Returns one tag key. A restricted one is 404 to a token without manageTagKeys. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(tag_key_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        providers: builtins.list[ProviderKey | str] | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[TagKey, TagKeyPage]:
        """List tag keys.

        Lists the tag keys the organization's cost carries, the preferred ones first and then by key. Hidden
        ones are listed. Restricted ones are left out for a token without manageTagKeys. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/tag-keys`.

        Args:
            providers: Only the tag keys the cost of one of these providers carries, by the provider's key
                such as `aws`. Repeat the parameter for several. Left out, those of every provider. At most
                109 values.
            search: Lists only the items whose key holds every word of the search, in any order, case ignored.
                A blank search lists every item; one longer than 200 characters is refused.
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
                    "providers": providers,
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
        tag_key_id: str,
        *,
        visibility: TagKeyVisibility | str | Unset = UNSET,
        is_restricted: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagKey:
        """Update tag key.

        Changes where a tag key stands in the console's menus and whether it is restricted, and returns it as
        stored. A field left out keeps its value, and null is refused. A restricted key is grouped by,
        filtered on and listed only for readers holding manageTagKeys; every other reader's cost read through
        it is refused with 403 tag_key_restricted. Needs an organization token with `manageTagKeys`.

        It sends `PATCH /v1/tag-keys/{tagKeyId}`.

        Args:
            tag_key_id: The tag key's ID.
            visibility: Where the key stands in the menus to filter and group by: `shown`, `preferred` to list
                it first, or `hidden` to leave it out. Left out, it stays as it is.
            is_restricted: Whether only those who may manage tag keys (`manageTagKeys`) can list the key and
                read cost by it. Left out, it stays as it is.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(tag_key_id,),
            json=UpdateTagKeyRequest(
                visibility=visibility, is_restricted=is_restricted
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
