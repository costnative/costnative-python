"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.allocation_rule import AllocationRule
from ..models.allocation_rule_page import AllocationRulePage
from ..models.allocation_rule_preview import AllocationRulePreview
from ..models.create_allocation_rule_request import CreateAllocationRuleRequest
from ..models.preview_allocation_rule_request import PreviewAllocationRuleRequest
from ..models.update_allocation_rule_request import UpdateAllocationRuleRequest
from ..types import UNSET, Unset

_CREATE: Operation[AllocationRule] = Operation(
    "allocation_rules.create",
    "POST",
    "/v1/allocation-rules",
    {201: AllocationRule.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "allocation_rules.delete", "DELETE", "/v1/allocation-rules/{allocationRuleId}", {}
)
_GET: Operation[AllocationRule] = Operation(
    "allocation_rules.get",
    "GET",
    "/v1/allocation-rules/{allocationRuleId}",
    {200: AllocationRule.from_dict},
    versioned=True,
)
_LIST: Operation[AllocationRulePage] = Operation(
    "allocation_rules.list",
    "GET",
    "/v1/allocation-rules",
    {200: AllocationRulePage.from_dict},
    largest_page=100,
)
_PREVIEW: Operation[AllocationRulePreview] = Operation(
    "allocation_rules.preview",
    "POST",
    "/v1/allocation-rules/preview",
    {200: AllocationRulePreview.from_dict},
)
_UPDATE: Operation[AllocationRule] = Operation(
    "allocation_rules.update",
    "PATCH",
    "/v1/allocation-rules/{allocationRuleId}",
    {200: AllocationRule.from_dict},
    versioned=True,
)


class AllocationRulesResource(Resource):
    """The operations of ``client.allocation_rules``."""

    def create(
        self,
        *,
        name: str,
        filter_: str,
        segment_id: str,
        workspace_id: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Create an allocation rule.

        Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/allocation-rules`.

        Args:
            name: The allocation rule's name. Spaces around it are removed. At most 200 characters.
            filter_: The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud'
                AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one
                condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, and a rule past
                that is refused.
            segment_id: The segment the claimed cost goes to, one of the same workspace.
            workspace_id: The workspace to create the allocation rule in. Left out, it is the client's
                `workspace_id`.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it is `100`. From -1000000 to 1000000.
            is_enabled: Whether the rule claims cost. Left out, it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateAllocationRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                filter_=filter_,
                segment_id=segment_id,
                priority=priority,
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        allocation_rule_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete an allocation rule.

        Allocation is evaluated at query time, so removing a rule restates every past month immediately. Needs
        a token with `manageCostAllocation` on the workspace.

        It sends `DELETE /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(allocation_rule_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        allocation_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Get an allocation rule.

        Returns one allocation rule as the list of rules answers it. Needs a token with `viewCostAllocation`
        on the workspace.

        It sends `GET /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(allocation_rule_id,),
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
    ) -> Pages[AllocationRule, AllocationRulePage]:
        """List allocation rules.

        Returns the workspace's rules in compiled precedence order, paged. The order is the meaning of the
        set, so reading every page in turn is also the export. Needs a token with `viewCostAllocation` on the
        workspace.

        It sends `GET /v1/allocation-rules`.

        Args:
            workspace_id: The workspace whose rules are listed. Left out, it is the client's `workspace_id`.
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

    def preview(
        self,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        filter_: str,
        segment_id: str,
        workspace_id: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        allocation_rule_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRulePreview:
        """Preview an allocation rule.

        Computes what the rule would move without creating it, on billed cost, so compare its percentages with
        the allocation coverage of `cost_basis` `billed`. Allocation is evaluated at query time, so enabling a
        rule restates history immediately. With `allocation_rule_id` it previews an edit of that rule, which
        answers 404 when the workspace has no such rule. It reads the workspace's committed cost, so it needs
        `viewCosts` as a cost read does. Needs a token with `viewCosts` and `viewCostAllocation` on the
        workspace.

        It sends `POST /v1/allocation-rules/preview`.

        Args:
            start_date: The first day of the window.
            end_date: The last day of the window, itself included. A window covers at most 366 days.
            filter_: The cost the rule would claim, as CQL such as `costs.service = 'Amazon Elastic Compute
                Cloud' AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least
                one condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, this one included.
            segment_id: The segment the claimed cost would go to, one of the same workspace.
            workspace_id: The workspace whose cost to preview the rule on. Left out, it is the client's
                `workspace_id`.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it is `100`. From -1000000 to 1000000.
            allocation_rule_id: The allocation rule the preview edits, so the cost it already claims is not
                counted twice. Left out, the preview is of a new rule.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PREVIEW,
            json=PreviewAllocationRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                start_date=start_date,
                end_date=end_date,
                filter_=filter_,
                segment_id=segment_id,
                priority=priority,
                allocation_rule_id=allocation_rule_id,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        allocation_rule_id: str,
        *,
        name: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        filter_: str | Unset = UNSET,
        segment_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Update allocation rule.

        Changes the fields the body names, and a field left out keeps its value. A rule always has each of
        them, so null is refused. isEnabled turns the rule on or off in one write with the other fields. Rules
        are read at query time, so a change restates every past month at once. Needs a token with
        `manageCostAllocation` on the workspace.

        It sends `PATCH /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            name: The allocation rule's name. Spaces around it are removed. Left out, it stays as it is. At
                most 200 characters.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it stays as it is. From -1000000 to 1000000.
            filter_: The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud'
                AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one
                condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, and a change past
                that is refused. Left out, it stays as it is.
            segment_id: The segment the claimed cost goes to, one of the same workspace. Left out, it stays as
                it is.
            is_enabled: Whether the rule claims cost. While it is off, the rule keeps its place in the order.
                Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(allocation_rule_id,),
            json=UpdateAllocationRuleRequest(
                name=name,
                priority=priority,
                filter_=filter_,
                segment_id=segment_id,
                is_enabled=is_enabled,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncAllocationRulesResource(AsyncResource):
    """The operations of ``client.allocation_rules``."""

    async def create(
        self,
        *,
        name: str,
        filter_: str,
        segment_id: str,
        workspace_id: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Create an allocation rule.

        Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/allocation-rules`.

        Args:
            name: The allocation rule's name. Spaces around it are removed. At most 200 characters.
            filter_: The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud'
                AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one
                condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, and a rule past
                that is refused.
            segment_id: The segment the claimed cost goes to, one of the same workspace.
            workspace_id: The workspace to create the allocation rule in. Left out, it is the client's
                `workspace_id`.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it is `100`. From -1000000 to 1000000.
            is_enabled: Whether the rule claims cost. Left out, it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateAllocationRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                filter_=filter_,
                segment_id=segment_id,
                priority=priority,
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        allocation_rule_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete an allocation rule.

        Allocation is evaluated at query time, so removing a rule restates every past month immediately. Needs
        a token with `manageCostAllocation` on the workspace.

        It sends `DELETE /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(allocation_rule_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        allocation_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Get an allocation rule.

        Returns one allocation rule as the list of rules answers it. Needs a token with `viewCostAllocation`
        on the workspace.

        It sends `GET /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(allocation_rule_id,),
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
    ) -> AsyncPages[AllocationRule, AllocationRulePage]:
        """List allocation rules.

        Returns the workspace's rules in compiled precedence order, paged. The order is the meaning of the
        set, so reading every page in turn is also the export. Needs a token with `viewCostAllocation` on the
        workspace.

        It sends `GET /v1/allocation-rules`.

        Args:
            workspace_id: The workspace whose rules are listed. Left out, it is the client's `workspace_id`.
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

    async def preview(
        self,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        filter_: str,
        segment_id: str,
        workspace_id: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        allocation_rule_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRulePreview:
        """Preview an allocation rule.

        Computes what the rule would move without creating it, on billed cost, so compare its percentages with
        the allocation coverage of `cost_basis` `billed`. Allocation is evaluated at query time, so enabling a
        rule restates history immediately. With `allocation_rule_id` it previews an edit of that rule, which
        answers 404 when the workspace has no such rule. It reads the workspace's committed cost, so it needs
        `viewCosts` as a cost read does. Needs a token with `viewCosts` and `viewCostAllocation` on the
        workspace.

        It sends `POST /v1/allocation-rules/preview`.

        Args:
            start_date: The first day of the window.
            end_date: The last day of the window, itself included. A window covers at most 366 days.
            filter_: The cost the rule would claim, as CQL such as `costs.service = 'Amazon Elastic Compute
                Cloud' AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least
                one condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, this one included.
            segment_id: The segment the claimed cost would go to, one of the same workspace.
            workspace_id: The workspace whose cost to preview the rule on. Left out, it is the client's
                `workspace_id`.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it is `100`. From -1000000 to 1000000.
            allocation_rule_id: The allocation rule the preview edits, so the cost it already claims is not
                counted twice. Left out, the preview is of a new rule.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PREVIEW,
            json=PreviewAllocationRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                start_date=start_date,
                end_date=end_date,
                filter_=filter_,
                segment_id=segment_id,
                priority=priority,
                allocation_rule_id=allocation_rule_id,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        allocation_rule_id: str,
        *,
        name: str | Unset = UNSET,
        priority: int | Unset = UNSET,
        filter_: str | Unset = UNSET,
        segment_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationRule:
        """Update allocation rule.

        Changes the fields the body names, and a field left out keeps its value. A rule always has each of
        them, so null is refused. isEnabled turns the rule on or off in one write with the other fields. Rules
        are read at query time, so a change restates every past month at once. Needs a token with
        `manageCostAllocation` on the workspace.

        It sends `PATCH /v1/allocation-rules/{allocationRuleId}`.

        Args:
            allocation_rule_id: The allocation rule's ID.
            name: The allocation rule's name. Spaces around it are removed. Left out, it stays as it is. At
                most 200 characters.
            priority: The rule's place in the order. A lower one is tried first, and the older rule goes first
                when two are equal. Left out, it stays as it is. From -1000000 to 1000000.
            filter_: The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud'
                AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one
                condition and cannot read a virtual tag, a segment, tag compliance or a connection. The
                workspace's enabled rules read at most 8 lookup table columns between them, and a change past
                that is refused. Left out, it stays as it is.
            segment_id: The segment the claimed cost goes to, one of the same workspace. Left out, it stays as
                it is.
            is_enabled: Whether the rule claims cost. While it is off, the rule keeps its place in the order.
                Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(allocation_rule_id,),
            json=UpdateAllocationRuleRequest(
                name=name,
                priority=priority,
                filter_=filter_,
                segment_id=segment_id,
                is_enabled=is_enabled,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
