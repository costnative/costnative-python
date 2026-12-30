"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource
from ..models.billed_resource import BilledResource
from ..models.billed_resource_page import BilledResourcePage
from ..types import UNSET, Unset

_LIST: Operation[BilledResourcePage] = Operation(
    "billed_resources.list",
    "GET",
    "/v1/billed-resources",
    {200: BilledResourcePage.from_dict},
    largest_page=100,
)


class BilledResourcesResource(Resource):
    """The operations of ``client.billed_resources``."""

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[BilledResource, BilledResourcePage]:
        """List the resources on the bill.

        Returns the resources the workspace's bills charged over its last 30 days, today included, the largest
        cost first, each with its cost, its first and last billed day, its owner, whether it meets the
        workspace's tag policy and its open savings findings. Resources that cost nothing to run are not on a
        bill, and neither is the resource of a charge that names none, such as tax or support. The cost is
        effective cost with tax and without credits and refunds, whatever the workspace's report default is.
        `meta` names the days and the cost read. A resource billed in two accounts, or in two currencies that
        are not converted, is one item for each. `savingsFindings` is null for a token that may not view
        findings. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/billed-resources`.

        Args:
            workspace_id: The workspace whose bills name the resources. Left out, it is the client's
                `workspace_id`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Each resource's cost counts only what matches. Omitted means no filter.
            search: Only resources whose id or name holds this text, in any case. At most 512 characters.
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
                    "filter": filter_,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncBilledResourcesResource(AsyncResource):
    """The operations of ``client.billed_resources``."""

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[BilledResource, BilledResourcePage]:
        """List the resources on the bill.

        Returns the resources the workspace's bills charged over its last 30 days, today included, the largest
        cost first, each with its cost, its first and last billed day, its owner, whether it meets the
        workspace's tag policy and its open savings findings. Resources that cost nothing to run are not on a
        bill, and neither is the resource of a charge that names none, such as tax or support. The cost is
        effective cost with tax and without credits and refunds, whatever the workspace's report default is.
        `meta` names the days and the cost read. A resource billed in two accounts, or in two currencies that
        are not converted, is one item for each. `savingsFindings` is null for a token that may not view
        findings. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/billed-resources`.

        Args:
            workspace_id: The workspace whose bills name the resources. Left out, it is the client's
                `workspace_id`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Each resource's cost counts only what matches. Omitted means no filter.
            search: Only resources whose id or name holds this text, in any case. At most 512 characters.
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
                    "filter": filter_,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
