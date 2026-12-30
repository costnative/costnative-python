"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.applied_resource_request import AppliedResourceRequest
from ..models.apply_cost_estimate_request import ApplyCostEstimateRequest
from ..models.cost_estimate import CostEstimate
from ..models.cost_estimate_page import CostEstimatePage
from ..models.cost_estimate_resource_request import CostEstimateResourceRequest
from ..models.cost_estimate_status import CostEstimateStatus
from ..models.cost_estimate_tag import CostEstimateTag
from ..models.submit_cost_estimate_request import SubmitCostEstimateRequest
from ..types import UNSET, Unset

_APPLY: Operation[CostEstimate] = Operation(
    "cost_estimates.apply",
    "POST",
    "/v1/cost-estimates/apply",
    {200: CostEstimate.from_dict},
)
_GET: Operation[CostEstimate] = Operation(
    "cost_estimates.get",
    "GET",
    "/v1/cost-estimates/{costEstimateId}",
    {200: CostEstimate.from_dict},
)
_LIST: Operation[CostEstimatePage] = Operation(
    "cost_estimates.list",
    "GET",
    "/v1/cost-estimates",
    {200: CostEstimatePage.from_dict},
    largest_page=100,
)
_SUBMIT: Operation[CostEstimate] = Operation(
    "cost_estimates.submit",
    "POST",
    "/v1/cost-estimates",
    {200: CostEstimate.from_dict, 201: CostEstimate.from_dict},
    idempotent=True,
)


class CostEstimatesResource(Resource):
    """The operations of ``client.cost_estimates``."""

    def apply(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        resources: Sequence[AppliedResourceRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Apply cost estimate.

        Records that the change an estimate was posted for was applied, today in the workspace's time zone,
        naming the estimate by the reference it was posted under, so CI needs no read access. Each created or
        replaced resource names the one to three ids it got; an address the estimate does not name as created
        or replaced is ignored. An estimate posted with a tag is measured by the tag, so every resource ID
        sent for it is ignored. The same apply again answers the estimate unchanged. The 30 days before the
        apply date and the 30 from it are measured once cost data covers them. The answer is the estimate,
        whose outcome, actual and resources read null without viewCosts on the workspace. A reference no
        estimate was posted for answers 404. The body is at most 5 MiB. Needs a token with
        `submitCostEstimates` on the workspace.

        It sends `POST /v1/cost-estimates/apply`.

        Args:
            workspace_id: The workspace the estimate is in. Left out, it is the client's `workspace_id`.
            repository: The repository the estimate was sent for. Goes with `pull_request`, never with `plan`.
            pull_request: The number of the pull request the estimate was sent for, from 1. Goes with
                `repository`.
            plan: The name of the planned change the estimate was sent for, when it has no pull request.
            resources: The created and replaced resources with their new IDs. One the estimate does not name
                as created or replaced is ignored, and all of them are when the estimate has a tag. Without a
                tag, send every one that was estimated to cost something: one left out is not found on the
                bill, and the estimate ends as `inconclusive`. At most 2000.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _APPLY,
            json=ApplyCostEstimateRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                repository=repository,
                pull_request=pull_request,
                plan=plan,
                resources=as_list(resources),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        cost_estimate_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Get cost estimate.

        Returns one estimate with each resource's planned and, once reconciled, measured monthly cost and
        whether the reconciliation found it. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-estimates/{costEstimateId}`.

        Args:
            cost_estimate_id: The cost estimate's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(cost_estimate_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        statuses: builtins.list[CostEstimateStatus | str] | None | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostEstimate, CostEstimatePage]:
        """List cost estimates.

        Returns the workspace's estimates newest first, each with its planned and measured totals and without
        its resources. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-estimates`.

        Args:
            workspace_id: The workspace whose cost estimates are listed. Left out, it is the client's
                `workspace_id`.
            statuses: Only the estimates with one of these statuses. Repeat the parameter for several. Left
                out, those with every status. At most 5 values.
            repository: Only the estimates posted for this repository.
            pull_request: Only the estimates posted for this pull request number.
            plan: Only the estimate posted for this named plan.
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
                    "statuses": statuses,
                    "repository": repository,
                    "pullRequest": pull_request,
                    "plan": plan,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def submit(
        self,
        *,
        source: str,
        currency: str,
        resources: Sequence[CostEstimateResourceRequest | Mapping[str, Any]],
        workspace_id: str | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        source_version: None | str | Unset = UNSET,
        commit: None | str | Unset = UNSET,
        url: None | str | Unset = UNSET,
        tag: CostEstimateTag | Mapping[str, Any] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Submit cost estimate.

        Posts a planned change's monthly cost estimate for a pull request of a repository, or a named plan, as
        CI does on every push. The first post for a reference creates the estimate (201); a later one replaces
        it whole (200) until the change is applied, after which a post answers 409. An estimate that is
        neither posted again nor applied for 90 days expires, and a later post opens it again. Costnative
        stores the figures as posted and prices nothing itself; a null monthly cost is one the estimator could
        not price, never zero. The answer is the estimate. The token CI posts with may hold
        submitCostEstimates alone and read no cost: without viewCosts on the workspace outcome, actual and
        resources read null. A workspace holds at most 1,000 proposed or applied estimates. The body is at
        most 5 MiB. Needs a token with `submitCostEstimates` on the workspace.

        It sends `POST /v1/cost-estimates`.

        Args:
            source: The tool that made the estimate, such as `infracost`. At most 100 characters.
            currency: The currency of every monthly cost in the estimate, as an ISO 4217 code such as `EUR`.
            resources: The resources the change creates, updates, replaces or deletes, each address once. At
                least 1 and at most 2000.
            workspace_id: The workspace to create the estimate in, whose cost it is later measured against.
                Left out, it is the client's `workspace_id`.
            repository: The repository of the pull request, such as `acme/infra`. Goes with `pull_request`,
                never with `plan`. At most 200 characters.
            pull_request: The number of the pull request the estimate is for, from 1. Goes with `repository`.
            plan: Your name for the planned change, such as `prod-2026-12-25`, when it has no pull request.
                Give each change a name of its own: once a change is applied, another estimate under its name
                answers 409. At most 200 characters.
            source_version: The version of that tool. At most 100 characters.
            commit: The commit the estimate was made at. At most 64 characters.
            url: Where a person can read the change, as an `https` address. Costnative links to it and never
                opens it. At most 2048 characters.
            tag: The tag that every resource of the change carries, to measure the whole change by it rather
                than resource by resource. The resources then name no `resourceIds`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SUBMIT,
            json=SubmitCostEstimateRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                source=source,
                currency=currency,
                resources=as_list(resources),
                repository=repository,
                pull_request=pull_request,
                plan=plan,
                source_version=source_version,
                commit=commit,
                url=url,
                tag=tag,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCostEstimatesResource(AsyncResource):
    """The operations of ``client.cost_estimates``."""

    async def apply(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        resources: Sequence[AppliedResourceRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Apply cost estimate.

        Records that the change an estimate was posted for was applied, today in the workspace's time zone,
        naming the estimate by the reference it was posted under, so CI needs no read access. Each created or
        replaced resource names the one to three ids it got; an address the estimate does not name as created
        or replaced is ignored. An estimate posted with a tag is measured by the tag, so every resource ID
        sent for it is ignored. The same apply again answers the estimate unchanged. The 30 days before the
        apply date and the 30 from it are measured once cost data covers them. The answer is the estimate,
        whose outcome, actual and resources read null without viewCosts on the workspace. A reference no
        estimate was posted for answers 404. The body is at most 5 MiB. Needs a token with
        `submitCostEstimates` on the workspace.

        It sends `POST /v1/cost-estimates/apply`.

        Args:
            workspace_id: The workspace the estimate is in. Left out, it is the client's `workspace_id`.
            repository: The repository the estimate was sent for. Goes with `pull_request`, never with `plan`.
            pull_request: The number of the pull request the estimate was sent for, from 1. Goes with
                `repository`.
            plan: The name of the planned change the estimate was sent for, when it has no pull request.
            resources: The created and replaced resources with their new IDs. One the estimate does not name
                as created or replaced is ignored, and all of them are when the estimate has a tag. Without a
                tag, send every one that was estimated to cost something: one left out is not found on the
                bill, and the estimate ends as `inconclusive`. At most 2000.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _APPLY,
            json=ApplyCostEstimateRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                repository=repository,
                pull_request=pull_request,
                plan=plan,
                resources=as_list(resources),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        cost_estimate_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Get cost estimate.

        Returns one estimate with each resource's planned and, once reconciled, measured monthly cost and
        whether the reconciliation found it. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-estimates/{costEstimateId}`.

        Args:
            cost_estimate_id: The cost estimate's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(cost_estimate_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        statuses: builtins.list[CostEstimateStatus | str] | None | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostEstimate, CostEstimatePage]:
        """List cost estimates.

        Returns the workspace's estimates newest first, each with its planned and measured totals and without
        its resources. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-estimates`.

        Args:
            workspace_id: The workspace whose cost estimates are listed. Left out, it is the client's
                `workspace_id`.
            statuses: Only the estimates with one of these statuses. Repeat the parameter for several. Left
                out, those with every status. At most 5 values.
            repository: Only the estimates posted for this repository.
            pull_request: Only the estimates posted for this pull request number.
            plan: Only the estimate posted for this named plan.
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
                    "statuses": statuses,
                    "repository": repository,
                    "pullRequest": pull_request,
                    "plan": plan,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def submit(
        self,
        *,
        source: str,
        currency: str,
        resources: Sequence[CostEstimateResourceRequest | Mapping[str, Any]],
        workspace_id: str | Unset = UNSET,
        repository: None | str | Unset = UNSET,
        pull_request: int | None | Unset = UNSET,
        plan: None | str | Unset = UNSET,
        source_version: None | str | Unset = UNSET,
        commit: None | str | Unset = UNSET,
        url: None | str | Unset = UNSET,
        tag: CostEstimateTag | Mapping[str, Any] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostEstimate:
        """Submit cost estimate.

        Posts a planned change's monthly cost estimate for a pull request of a repository, or a named plan, as
        CI does on every push. The first post for a reference creates the estimate (201); a later one replaces
        it whole (200) until the change is applied, after which a post answers 409. An estimate that is
        neither posted again nor applied for 90 days expires, and a later post opens it again. Costnative
        stores the figures as posted and prices nothing itself; a null monthly cost is one the estimator could
        not price, never zero. The answer is the estimate. The token CI posts with may hold
        submitCostEstimates alone and read no cost: without viewCosts on the workspace outcome, actual and
        resources read null. A workspace holds at most 1,000 proposed or applied estimates. The body is at
        most 5 MiB. Needs a token with `submitCostEstimates` on the workspace.

        It sends `POST /v1/cost-estimates`.

        Args:
            source: The tool that made the estimate, such as `infracost`. At most 100 characters.
            currency: The currency of every monthly cost in the estimate, as an ISO 4217 code such as `EUR`.
            resources: The resources the change creates, updates, replaces or deletes, each address once. At
                least 1 and at most 2000.
            workspace_id: The workspace to create the estimate in, whose cost it is later measured against.
                Left out, it is the client's `workspace_id`.
            repository: The repository of the pull request, such as `acme/infra`. Goes with `pull_request`,
                never with `plan`. At most 200 characters.
            pull_request: The number of the pull request the estimate is for, from 1. Goes with `repository`.
            plan: Your name for the planned change, such as `prod-2026-12-25`, when it has no pull request.
                Give each change a name of its own: once a change is applied, another estimate under its name
                answers 409. At most 200 characters.
            source_version: The version of that tool. At most 100 characters.
            commit: The commit the estimate was made at. At most 64 characters.
            url: Where a person can read the change, as an `https` address. Costnative links to it and never
                opens it. At most 2048 characters.
            tag: The tag that every resource of the change carries, to measure the whole change by it rather
                than resource by resource. The resources then name no `resourceIds`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SUBMIT,
            json=SubmitCostEstimateRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                source=source,
                currency=currency,
                resources=as_list(resources),
                repository=repository,
                pull_request=pull_request,
                plan=plan,
                source_version=source_version,
                commit=commit,
                url=url,
                tag=tag,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )
