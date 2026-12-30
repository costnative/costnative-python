"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.cost_adjustment import CostAdjustment
from ..models.cost_adjustment_page import CostAdjustmentPage
from ..models.create_cost_adjustment_request import CreateCostAdjustmentRequest
from ..models.provider_key import ProviderKey
from ..models.update_cost_adjustment_request import UpdateCostAdjustmentRequest
from ..types import UNSET, Unset

_CREATE: Operation[CostAdjustment] = Operation(
    "cost_adjustments.create",
    "POST",
    "/v1/cost-adjustments",
    {201: CostAdjustment.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "cost_adjustments.delete", "DELETE", "/v1/cost-adjustments/{costAdjustmentId}", {}
)
_GET: Operation[CostAdjustment] = Operation(
    "cost_adjustments.get",
    "GET",
    "/v1/cost-adjustments/{costAdjustmentId}",
    {200: CostAdjustment.from_dict},
    versioned=True,
)
_LIST: Operation[CostAdjustmentPage] = Operation(
    "cost_adjustments.list",
    "GET",
    "/v1/cost-adjustments",
    {200: CostAdjustmentPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[CostAdjustment] = Operation(
    "cost_adjustments.update",
    "PATCH",
    "/v1/cost-adjustments/{costAdjustmentId}",
    {200: CostAdjustment.from_dict},
    versioned=True,
)


class CostAdjustmentsResource(Resource):
    """The operations of ``client.cost_adjustments``."""

    def create(
        self,
        *,
        name: str,
        percent: float,
        start_date: datetime.date,
        end_date: datetime.date | None | Unset = UNSET,
        provider: None | ProviderKey | str | Unset = UNSET,
        connection_id: None | str | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        priority: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Create cost adjustment.

        States a discount or markup the provider's bill leaves out, in percent of effective cost over one
        provider or one connection. Every read of effective cost counts it at once, past months included, and
        billed, list and contracted cost never move. priority gives its place in the order they are tried in,
        the lowest first, and without one it is tried after those already there. The others keep their
        priority, so several can be created at once in any order, each with its own. An organization holds at
        most 20. Needs an organization token with `manageConnections`.

        It sends `POST /v1/cost-adjustments`.

        Args:
            name: The cost adjustment's name, by which a cost report names it. Spaces around it are dropped,
                and it cannot be blank. At most 100 characters.
            percent: What is added to effective cost, in percent of it, such as `-10` for ten percent less. It
                has at most two decimals and is not 0. From -90 to 100.
            start_date: The first day whose charges are adjusted. From 2000-01-01 to 2099-12-31.
            end_date: The last day whose charges are adjusted, itself included. Left out, the cost adjustment
                has no end. From `start_date` to 2099-12-31.
            provider: The provider whose connections are all adjusted, those added later too, such as `aws`.
                Send this or `connection_id`, never both.
            connection_id: The one connection that is adjusted. Send this or `provider`, never both.
            service_names: The only services that are adjusted, by the provider's name for them. Left out or
                null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
            account_ids: The only accounts that are adjusted, by the provider's own ID of them. Left out or
                null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
            priority: The cost adjustment's place in the order. A lower one is tried first, and a charge takes
                the first one that covers it and no other. Of two that are equal, the one given it last goes
                first. Gaps are allowed, and the others keep theirs. Left out, it comes after all the others.
                Send one when another has 1000000 already. From 1 to 1000000.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateCostAdjustmentRequest(
                name=name,
                percent=percent,
                start_date=start_date,
                end_date=end_date,
                provider=provider,
                connection_id=connection_id,
                service_names=service_names,
                account_ids=account_ids,
                priority=priority,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        cost_adjustment_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost adjustment.

        Deletes an adjustment, so the effective cost it changed reads as the provider's again at once, past
        months included. Needs an organization token with `manageConnections`.

        It sends `DELETE /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(cost_adjustment_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        cost_adjustment_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Get cost adjustment.

        Returns one of the organization's cost adjustments. Needs an organization token with
        `viewConnections`.

        It sends `GET /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(cost_adjustment_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostAdjustment, CostAdjustmentPage]:
        """List cost adjustments.

        Returns the organization's own discounts and markups on effective cost, in the order they are tried
        in: a cost line takes the first that matches it and no second. Needs an organization token with
        `viewConnections`.

        It sends `GET /v1/cost-adjustments`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    def update(
        self,
        cost_adjustment_id: str,
        *,
        name: str | Unset = UNSET,
        percent: float | Unset = UNSET,
        start_date: datetime.date | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        provider: None | ProviderKey | str | Unset = UNSET,
        connection_id: None | str | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        priority: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Update cost adjustment.

        Changes the terms the body names, and a term left out keeps its value. serviceNames and accountIds are
        each replaced whole, and null covers every one. A connection takes the place of the provider the
        adjustment covers and a provider that of the connection, so null for one is taken only beside the
        other. priority moves it in the order they are tried in, the lowest first, and the others keep theirs.
        Every read of effective cost counts the new terms at once, past months included. Needs an organization
        token with `manageConnections`.

        It sends `PATCH /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            name: The cost adjustment's name, by which a cost report names it. Spaces around it are dropped,
                and it cannot be blank. Left out, it stays as it is. At most 100 characters.
            percent: What is added to effective cost, in percent of it, such as `-10` for ten percent less. It
                has at most two decimals and is not 0. Left out, it stays as it is. From -90 to 100.
            start_date: The first day whose charges are adjusted. Left out, it stays as it is. From 2000-01-01
                to 2099-12-31.
            end_date: The last day whose charges are adjusted, itself included. Null removes it, so the cost
                adjustment has no end. Left out, it stays as it is. From the start date to 2099-12-31.
            provider: The provider whose connections are all adjusted, those added later too, in place of the
                one in `connection_id`. Null is taken only beside a `connection_id`. Left out, it stays as it
                is.
            connection_id: The one connection that is adjusted, in place of every one of a `provider`. Null is
                taken only beside a `provider`. Left out, it stays as it is.
            service_names: Replaces the only services that are adjusted, by the provider's name for them. Null
                adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank
                and each at most 512 characters.
            account_ids: Replaces the only accounts that are adjusted, by the provider's own ID of them. Null
                adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank
                and each at most 512 characters.
            priority: The cost adjustment's place in the order. A lower one is tried first, and a charge takes
                the first one that covers it and no other. Of two that are equal, the one given it last goes
                first. Gaps are allowed, and the others keep theirs. Left out, it stays as it is. From 1 to
                1000000.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(cost_adjustment_id,),
            json=UpdateCostAdjustmentRequest(
                name=name,
                percent=percent,
                start_date=start_date,
                end_date=end_date,
                provider=provider,
                connection_id=connection_id,
                service_names=service_names,
                account_ids=account_ids,
                priority=priority,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCostAdjustmentsResource(AsyncResource):
    """The operations of ``client.cost_adjustments``."""

    async def create(
        self,
        *,
        name: str,
        percent: float,
        start_date: datetime.date,
        end_date: datetime.date | None | Unset = UNSET,
        provider: None | ProviderKey | str | Unset = UNSET,
        connection_id: None | str | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        priority: int | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Create cost adjustment.

        States a discount or markup the provider's bill leaves out, in percent of effective cost over one
        provider or one connection. Every read of effective cost counts it at once, past months included, and
        billed, list and contracted cost never move. priority gives its place in the order they are tried in,
        the lowest first, and without one it is tried after those already there. The others keep their
        priority, so several can be created at once in any order, each with its own. An organization holds at
        most 20. Needs an organization token with `manageConnections`.

        It sends `POST /v1/cost-adjustments`.

        Args:
            name: The cost adjustment's name, by which a cost report names it. Spaces around it are dropped,
                and it cannot be blank. At most 100 characters.
            percent: What is added to effective cost, in percent of it, such as `-10` for ten percent less. It
                has at most two decimals and is not 0. From -90 to 100.
            start_date: The first day whose charges are adjusted. From 2000-01-01 to 2099-12-31.
            end_date: The last day whose charges are adjusted, itself included. Left out, the cost adjustment
                has no end. From `start_date` to 2099-12-31.
            provider: The provider whose connections are all adjusted, those added later too, such as `aws`.
                Send this or `connection_id`, never both.
            connection_id: The one connection that is adjusted. Send this or `provider`, never both.
            service_names: The only services that are adjusted, by the provider's name for them. Left out or
                null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
            account_ids: The only accounts that are adjusted, by the provider's own ID of them. Left out or
                null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
            priority: The cost adjustment's place in the order. A lower one is tried first, and a charge takes
                the first one that covers it and no other. Of two that are equal, the one given it last goes
                first. Gaps are allowed, and the others keep theirs. Left out, it comes after all the others.
                Send one when another has 1000000 already. From 1 to 1000000.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateCostAdjustmentRequest(
                name=name,
                percent=percent,
                start_date=start_date,
                end_date=end_date,
                provider=provider,
                connection_id=connection_id,
                service_names=service_names,
                account_ids=account_ids,
                priority=priority,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        cost_adjustment_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost adjustment.

        Deletes an adjustment, so the effective cost it changed reads as the provider's again at once, past
        months included. Needs an organization token with `manageConnections`.

        It sends `DELETE /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(cost_adjustment_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        cost_adjustment_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Get cost adjustment.

        Returns one of the organization's cost adjustments. Needs an organization token with
        `viewConnections`.

        It sends `GET /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(cost_adjustment_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostAdjustment, CostAdjustmentPage]:
        """List cost adjustments.

        Returns the organization's own discounts and markups on effective cost, in the order they are tried
        in: a cost line takes the first that matches it and no second. Needs an organization token with
        `viewConnections`.

        It sends `GET /v1/cost-adjustments`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    async def update(
        self,
        cost_adjustment_id: str,
        *,
        name: str | Unset = UNSET,
        percent: float | Unset = UNSET,
        start_date: datetime.date | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        provider: None | ProviderKey | str | Unset = UNSET,
        connection_id: None | str | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        priority: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAdjustment:
        """Update cost adjustment.

        Changes the terms the body names, and a term left out keeps its value. serviceNames and accountIds are
        each replaced whole, and null covers every one. A connection takes the place of the provider the
        adjustment covers and a provider that of the connection, so null for one is taken only beside the
        other. priority moves it in the order they are tried in, the lowest first, and the others keep theirs.
        Every read of effective cost counts the new terms at once, past months included. Needs an organization
        token with `manageConnections`.

        It sends `PATCH /v1/cost-adjustments/{costAdjustmentId}`.

        Args:
            cost_adjustment_id: The cost adjustment's ID.
            name: The cost adjustment's name, by which a cost report names it. Spaces around it are dropped,
                and it cannot be blank. Left out, it stays as it is. At most 100 characters.
            percent: What is added to effective cost, in percent of it, such as `-10` for ten percent less. It
                has at most two decimals and is not 0. Left out, it stays as it is. From -90 to 100.
            start_date: The first day whose charges are adjusted. Left out, it stays as it is. From 2000-01-01
                to 2099-12-31.
            end_date: The last day whose charges are adjusted, itself included. Null removes it, so the cost
                adjustment has no end. Left out, it stays as it is. From the start date to 2099-12-31.
            provider: The provider whose connections are all adjusted, those added later too, in place of the
                one in `connection_id`. Null is taken only beside a `connection_id`. Left out, it stays as it
                is.
            connection_id: The one connection that is adjusted, in place of every one of a `provider`. Null is
                taken only beside a `provider`. Left out, it stays as it is.
            service_names: Replaces the only services that are adjusted, by the provider's name for them. Null
                adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank
                and each at most 512 characters.
            account_ids: Replaces the only accounts that are adjusted, by the provider's own ID of them. Null
                adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank
                and each at most 512 characters.
            priority: The cost adjustment's place in the order. A lower one is tried first, and a charge takes
                the first one that covers it and no other. Of two that are equal, the one given it last goes
                first. Gaps are allowed, and the others keep theirs. Left out, it stays as it is. From 1 to
                1000000.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(cost_adjustment_id,),
            json=UpdateCostAdjustmentRequest(
                name=name,
                percent=percent,
                start_date=start_date,
                end_date=end_date,
                provider=provider,
                connection_id=connection_id,
                service_names=service_names,
                account_ids=account_ids,
                priority=priority,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
