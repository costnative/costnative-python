"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.create_virtual_tag_request import CreateVirtualTagRequest
from ..models.preview_virtual_tag_request import PreviewVirtualTagRequest
from ..models.update_virtual_tag_request import UpdateVirtualTagRequest
from ..models.virtual_tag import VirtualTag
from ..models.virtual_tag_page import VirtualTagPage
from ..models.virtual_tag_preview import VirtualTagPreview
from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
from ..models.virtual_tag_value_mapping_request import VirtualTagValueMappingRequest
from ..types import UNSET, Unset

_CREATE: Operation[VirtualTag] = Operation(
    "virtual_tags.create",
    "POST",
    "/v1/virtual-tags",
    {201: VirtualTag.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "virtual_tags.delete", "DELETE", "/v1/virtual-tags/{virtualTagId}", {}
)
_GET: Operation[VirtualTag] = Operation(
    "virtual_tags.get",
    "GET",
    "/v1/virtual-tags/{virtualTagId}",
    {200: VirtualTag.from_dict},
    versioned=True,
)
_LIST: Operation[VirtualTagPage] = Operation(
    "virtual_tags.list",
    "GET",
    "/v1/virtual-tags",
    {200: VirtualTagPage.from_dict},
    largest_page=100,
)
_PREVIEW: Operation[VirtualTagPreview] = Operation(
    "virtual_tags.preview",
    "POST",
    "/v1/virtual-tags/preview",
    {200: VirtualTagPreview.from_dict},
)
_UPDATE: Operation[VirtualTag] = Operation(
    "virtual_tags.update",
    "PATCH",
    "/v1/virtual-tags/{virtualTagId}",
    {200: VirtualTag.from_dict},
    versioned=True,
)


class VirtualTagsResource(Resource):
    """The operations of ``client.virtual_tags``."""

    def create(
        self,
        *,
        key: str,
        workspace_id: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        default_value: None | str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Create virtual tag.

        Creates a virtual tag. Refused with 409 conflict when the workspace has a virtual tag with the key. A
        workspace holds at most 50 virtual tags. Needs a token with `manageTags` on the workspace.

        It sends `POST /v1/virtual-tags`.

        Args:
            key: The virtual tag's key, which reports show as its name. No other virtual tag of the workspace
                may have it, and it cannot begin as the `k8s:` and `ai:` keys do. At most 128 characters.
            workspace_id: The workspace to create the virtual tag in. Left out, it is the client's
                `workspace_id`.
            description: What the virtual tag is for, in the words of whoever keeps it. At most 1000
                characters.
            default_value: The value of cost that no tag key and no rule gives one. Left out, such cost has
                none. At most 256 characters.
            provider_tag_keys: The providers' tag keys to read before the rules, in order. The first one that
                holds a value gives the virtual tag its value. Without any, at least one rule is needed. At
                most 10.
            rules: The rules, in order, for cost that no tag key gives a value. The first one that matches
                gives its value. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key, a rule or the default
                gave them. At most 100.
            owner_user_id: The member who answers for the virtual tag, who must be able to view the
                workspace's virtual tags. Left out, it has no owner.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateVirtualTagRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                key=key,
                description=description,
                default_value=default_value,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                owner_user_id=owner_user_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        virtual_tag_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete virtual tag.

        Deletes a virtual tag. Refused with 409 in_use, naming them, while allocation rules, cost reports,
        dashboards, budgets, cost alerts, report schedules, saved filters, calculations or other virtual tags
        use it. Needs a token with `manageTags` on the workspace.

        It sends `DELETE /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(virtual_tag_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        virtual_tag_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Get virtual tag.

        Returns a specific virtual tag. Needs a token with `viewTags` on the workspace.

        It sends `GET /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(virtual_tag_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[VirtualTag, VirtualTagPage]:
        """List virtual tags.

        Returns the workspace's virtual tags, by key. A template the workspace was created with is left out
        until a member turns it on in the console or a virtual tag is created under its key. Needs a token
        with `viewTags` on the workspace.

        It sends `GET /v1/virtual-tags`.

        Args:
            workspace_id: The workspace whose virtual tags are listed. Left out, it is the client's
                `workspace_id`.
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
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def preview(
        self,
        *,
        key: str,
        workspace_id: str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTagPreview:
        """Preview virtual tag.

        Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending on
        the workspace's today, and returns the cost per value the tag would assign, largest first, with the
        cost of the values past the 50 largest in `other_cost`. Cost no tag key or rule matched has a null
        `value`. The definition is validated as a create would validate it, and nothing is saved. It reads
        cost by filters the caller writes, so it needs `viewCosts` beside `manageTags`. Needs a token with
        `viewCosts` and `manageTags` on the workspace.

        It sends `POST /v1/virtual-tags/preview`.

        Args:
            key: The virtual tag's key. At most 128 characters.
            workspace_id: The workspace whose cost to read. Left out, it is the client's `workspace_id`.
            provider_tag_keys: The providers' tag keys to read before the rules, in order. The first one that
                holds a value gives the virtual tag its value. Without any, at least one rule is needed. At
                most 10.
            rules: The rules, in order, for cost that no tag key gives a value. The first one that matches
                gives its value. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key or a rule gave them. At
                most 100.
            start_date: The first day of the window. Left out, the window is the 30 days up to `end_date`.
            end_date: The last day of the window, itself included. Left out, it is today in the workspace's
                calendar.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PREVIEW,
            json=PreviewVirtualTagRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                key=key,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                start_date=start_date,
                end_date=end_date,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        virtual_tag_id: str,
        *,
        key: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        default_value: None | str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Update virtual tag.

        Changes the fields the body names. A field left out keeps its value, and null empties a field that can
        be empty. providerTagKeys, rules and valueMappings are replaced whole, and an empty list removes them.
        Refused with 409 conflict when another virtual tag of the workspace has the new key. Needs a token
        with `manageTags` on the workspace.

        It sends `PATCH /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            key: The virtual tag's key, which reports show as its name. No other virtual tag of the workspace
                may have it, and it cannot begin as the `k8s:` and `ai:` keys do. Left out, it stays as it is.
                At most 128 characters.
            description: What the virtual tag is for, in the words of whoever keeps it. Null removes it. Left
                out, it stays as it is. At most 1000 characters.
            default_value: The value of cost that no tag key and no rule gives one. Null removes it, and such
                cost has none. Left out, it stays as it is. At most 256 characters.
            provider_tag_keys: The providers' tag keys to read before the rules, in order, in place of the
                ones it has. An empty list removes them all, as long as one rule remains. Left out, they stay
                as they are. At most 10.
            rules: The rules, in order, in place of the ones it has. The first one that matches gives its
                value. An empty list removes them all, as long as one tag key remains. Left out, they stay as
                they are. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key, a rule or the default
                gave them, in place of the ones the virtual tag has. An empty list removes them all. Left out,
                they stay as they are. At most 100.
            owner_user_id: The member who answers for the virtual tag, who must be able to view the
                workspace's virtual tags. Null removes the owner. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(virtual_tag_id,),
            json=UpdateVirtualTagRequest(
                key=key,
                description=description,
                default_value=default_value,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                owner_user_id=owner_user_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncVirtualTagsResource(AsyncResource):
    """The operations of ``client.virtual_tags``."""

    async def create(
        self,
        *,
        key: str,
        workspace_id: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        default_value: None | str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Create virtual tag.

        Creates a virtual tag. Refused with 409 conflict when the workspace has a virtual tag with the key. A
        workspace holds at most 50 virtual tags. Needs a token with `manageTags` on the workspace.

        It sends `POST /v1/virtual-tags`.

        Args:
            key: The virtual tag's key, which reports show as its name. No other virtual tag of the workspace
                may have it, and it cannot begin as the `k8s:` and `ai:` keys do. At most 128 characters.
            workspace_id: The workspace to create the virtual tag in. Left out, it is the client's
                `workspace_id`.
            description: What the virtual tag is for, in the words of whoever keeps it. At most 1000
                characters.
            default_value: The value of cost that no tag key and no rule gives one. Left out, such cost has
                none. At most 256 characters.
            provider_tag_keys: The providers' tag keys to read before the rules, in order. The first one that
                holds a value gives the virtual tag its value. Without any, at least one rule is needed. At
                most 10.
            rules: The rules, in order, for cost that no tag key gives a value. The first one that matches
                gives its value. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key, a rule or the default
                gave them. At most 100.
            owner_user_id: The member who answers for the virtual tag, who must be able to view the
                workspace's virtual tags. Left out, it has no owner.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateVirtualTagRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                key=key,
                description=description,
                default_value=default_value,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                owner_user_id=owner_user_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        virtual_tag_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete virtual tag.

        Deletes a virtual tag. Refused with 409 in_use, naming them, while allocation rules, cost reports,
        dashboards, budgets, cost alerts, report schedules, saved filters, calculations or other virtual tags
        use it. Needs a token with `manageTags` on the workspace.

        It sends `DELETE /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(virtual_tag_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        virtual_tag_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Get virtual tag.

        Returns a specific virtual tag. Needs a token with `viewTags` on the workspace.

        It sends `GET /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(virtual_tag_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[VirtualTag, VirtualTagPage]:
        """List virtual tags.

        Returns the workspace's virtual tags, by key. A template the workspace was created with is left out
        until a member turns it on in the console or a virtual tag is created under its key. Needs a token
        with `viewTags` on the workspace.

        It sends `GET /v1/virtual-tags`.

        Args:
            workspace_id: The workspace whose virtual tags are listed. Left out, it is the client's
                `workspace_id`.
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
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def preview(
        self,
        *,
        key: str,
        workspace_id: str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTagPreview:
        """Preview virtual tag.

        Groups the workspace's cost by an unsaved virtual tag over a window, by default the 30 days ending on
        the workspace's today, and returns the cost per value the tag would assign, largest first, with the
        cost of the values past the 50 largest in `other_cost`. Cost no tag key or rule matched has a null
        `value`. The definition is validated as a create would validate it, and nothing is saved. It reads
        cost by filters the caller writes, so it needs `viewCosts` beside `manageTags`. Needs a token with
        `viewCosts` and `manageTags` on the workspace.

        It sends `POST /v1/virtual-tags/preview`.

        Args:
            key: The virtual tag's key. At most 128 characters.
            workspace_id: The workspace whose cost to read. Left out, it is the client's `workspace_id`.
            provider_tag_keys: The providers' tag keys to read before the rules, in order. The first one that
                holds a value gives the virtual tag its value. Without any, at least one rule is needed. At
                most 10.
            rules: The rules, in order, for cost that no tag key gives a value. The first one that matches
                gives its value. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key or a rule gave them. At
                most 100.
            start_date: The first day of the window. Left out, the window is the 30 days up to `end_date`.
            end_date: The last day of the window, itself included. Left out, it is today in the workspace's
                calendar.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PREVIEW,
            json=PreviewVirtualTagRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                key=key,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                start_date=start_date,
                end_date=end_date,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        virtual_tag_id: str,
        *,
        key: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        default_value: None | str | Unset = UNSET,
        provider_tag_keys: builtins.list[str] | Unset = UNSET,
        rules: Sequence[VirtualTagRuleRequest | Mapping[str, Any]] | Unset = UNSET,
        value_mappings: Sequence[VirtualTagValueMappingRequest | Mapping[str, Any]]
        | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> VirtualTag:
        """Update virtual tag.

        Changes the fields the body names. A field left out keeps its value, and null empties a field that can
        be empty. providerTagKeys, rules and valueMappings are replaced whole, and an empty list removes them.
        Refused with 409 conflict when another virtual tag of the workspace has the new key. Needs a token
        with `manageTags` on the workspace.

        It sends `PATCH /v1/virtual-tags/{virtualTagId}`.

        Args:
            virtual_tag_id: The virtual tag's ID.
            key: The virtual tag's key, which reports show as its name. No other virtual tag of the workspace
                may have it, and it cannot begin as the `k8s:` and `ai:` keys do. Left out, it stays as it is.
                At most 128 characters.
            description: What the virtual tag is for, in the words of whoever keeps it. Null removes it. Left
                out, it stays as it is. At most 1000 characters.
            default_value: The value of cost that no tag key and no rule gives one. Null removes it, and such
                cost has none. Left out, it stays as it is. At most 256 characters.
            provider_tag_keys: The providers' tag keys to read before the rules, in order, in place of the
                ones it has. An empty list removes them all, as long as one rule remains. Left out, they stay
                as they are. At most 10.
            rules: The rules, in order, in place of the ones it has. The first one that matches gives its
                value. An empty list removes them all, as long as one tag key remains. Left out, they stay as
                they are. At most 50.
            value_mappings: The spellings that read as one value, whether a tag key, a rule or the default
                gave them, in place of the ones the virtual tag has. An empty list removes them all. Left out,
                they stay as they are. At most 100.
            owner_user_id: The member who answers for the virtual tag, who must be able to view the
                workspace's virtual tags. Null removes the owner. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(virtual_tag_id,),
            json=UpdateVirtualTagRequest(
                key=key,
                description=description,
                default_value=default_value,
                provider_tag_keys=provider_tag_keys,
                rules=as_list(rules),
                value_mappings=as_list(value_mappings),
                owner_user_id=owner_user_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
