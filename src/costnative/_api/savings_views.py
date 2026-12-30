"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import decimal

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_savings_view_request import CreateSavingsViewRequest
from ..models.savings_finding_rating import SavingsFindingRating
from ..models.savings_finding_source import SavingsFindingSource
from ..models.savings_finding_stage import SavingsFindingStage
from ..models.savings_finding_type import SavingsFindingType
from ..models.savings_view import SavingsView
from ..models.savings_view_page import SavingsViewPage
from ..models.update_savings_view_request import UpdateSavingsViewRequest
from ..types import UNSET, Unset

_CREATE: Operation[SavingsView] = Operation(
    "savings_views.create",
    "POST",
    "/v1/savings-views",
    {201: SavingsView.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "savings_views.delete", "DELETE", "/v1/savings-views/{savingsViewId}", {}
)
_GET: Operation[SavingsView] = Operation(
    "savings_views.get",
    "GET",
    "/v1/savings-views/{savingsViewId}",
    {200: SavingsView.from_dict},
    versioned=True,
)
_LIST: Operation[SavingsViewPage] = Operation(
    "savings_views.list",
    "GET",
    "/v1/savings-views",
    {200: SavingsViewPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[SavingsView] = Operation(
    "savings_views.update",
    "PATCH",
    "/v1/savings-views/{savingsViewId}",
    {200: SavingsView.from_dict},
    versioned=True,
)


class SavingsViewsResource(Resource):
    """The operations of ``client.savings_views``."""

    def create(
        self,
        *,
        name: str,
        stage: SavingsFindingStage | str,
        workspace_id: str | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Create savings view.

        Saves a set of savings queue filters as a named view of the workspace. Needs a token with
        `manageSavingsFindings` on the workspace.

        It sends `POST /v1/savings-views`.

        Args:
            name: The savings view's name. Spaces around it are dropped, and it cannot be blank. At most 200
                characters.
            stage: The stage of the savings queue the view opens: `toReview`, `inProgress`, `verified` or
                `closed`.
            workspace_id: The workspace to create the savings view in. Left out, it is the client's
                `workspace_id`.
            sources: Where the view's savings findings come from, such as `manual` for the workspace's own or
                `awsCostOptimizationHub`, each named once. Left out or null, every source counts.
            types: What the view's savings findings ask for, such as `rightsizing`, `idle` or
                `commitmentPurchase`, each named once. Left out or null, every kind counts.
            connection_ids: The connections whose savings findings the view lists, each one the workspace
                reads and named once. Left out or null, every connection counts. From 1 to 50.
            min_monthly_saving: The smallest estimated monthly saving the view lists, compared in each savings
                finding's own currency. Left out, every saving counts. 0 or more, below 10^20 and with at most
                8 decimal places.
            account_ids: The accounts, subscriptions, projects or clusters whose savings findings the view
                lists, as a finding's `accountId` names them, whatever the casing. Left out or null, every
                account counts. At most 50, each named once and of 1 to 256 characters.
            regions: The regions whose savings findings the view lists, as a finding's `region` names them,
                whatever the casing. Left out or null, every region counts, and so do findings without one. At
                most 50, each named once and of 1 to 256 characters.
            found_within_days: How many days back the view lists savings findings from, by the UTC day each
                was found, today included. Left out, every finding counts. From 1 to 365.
            owner_segment_id: The segment whose savings findings the view lists, without those assigned to
                another owner. Only one of `owner_segment_id`, `owner_name` and `without_owner` can be set.
            owner_name: The assigned owner whose savings findings the view lists, whatever the casing. Only
                one of `owner_segment_id`, `owner_name` and `without_owner` can be set. Spaces around it are
                dropped, and it cannot be blank. At most 200 characters.
            without_owner: Whether the view lists only savings findings that have neither an assigned owner
                nor a segment. Left out, it is `false`. Only one of `owner_segment_id`, `owner_name` and
                `without_owner` can be set.
            efforts: The efforts of the savings findings the view lists: `low`, `medium` or `high`, each named
                once. Left out or null, every effort counts.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateSavingsViewRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                stage=stage,
                sources=sources,
                types=types,
                connection_ids=connection_ids,
                min_monthly_saving=min_monthly_saving,
                account_ids=account_ids,
                regions=regions,
                found_within_days=found_within_days,
                owner_segment_id=owner_segment_id,
                owner_name=owner_name,
                without_owner=without_owner,
                efforts=efforts,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        savings_view_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete savings view.

        Deletes a savings view of the savings queue. The dashboard widgets that show it are deleted too. The
        savings findings it listed stay. Needs a token with `manageSavingsFindings` on the workspace.

        It sends `DELETE /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(savings_view_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        savings_view_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Get savings view.

        Returns a savings view of the workspace's savings queue. Needs a token with `viewSavingsFindings` on
        the workspace.

        It sends `GET /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(savings_view_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[SavingsView, SavingsViewPage]:
        """List savings views.

        Returns the workspace's savings views of the savings queue, by name. Needs a token with
        `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-views`.

        Args:
            workspace_id: The workspace whose savings views are listed. Left out, it is the client's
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
        savings_view_id: str,
        *,
        name: str | Unset = UNSET,
        stage: SavingsFindingStage | str | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Update savings view.

        Changes the fields the body names. A field left out keeps its value and null clears a filter. Each
        list is replaced whole and cannot be empty. The three owner filters are alternatives, so one with a
        value takes the place of the one the view has. Needs a token with `manageSavingsFindings` on the
        workspace.

        It sends `PATCH /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            name: The savings view's name. Spaces around it are dropped, and it cannot be blank. Left out, it
                stays as it is. At most 200 characters.
            stage: The stage of the savings queue the view opens: `toReview` holds the `open` savings
                findings, `inProgress` the `accepted` and `implemented` ones, `verified` the `verified` ones
                and `closed` the `declined` and `withdrawn` ones. Left out, it stays as it is.
            sources: Where the view's savings findings come from, such as `manual` for the workspace's own or
                `awsCostOptimizationHub`, each named once. Null counts every source. Left out, they stay as
                they are.
            types: What the view's savings findings ask for, such as `rightsizing`, `idle` or
                `commitmentPurchase`, each named once. Null counts every kind. Left out, they stay as they
                are.
            connection_ids: The connections whose savings findings the view lists, each named once. One the
                view does not name yet has to be one the workspace reads. Null counts every connection. Left
                out, they stay as they are. At most 50.
            min_monthly_saving: The smallest estimated monthly saving the view lists, compared in each savings
                finding's own currency. Null counts every saving. Left out, it stays as it is. 0 or more,
                below 10^20 and with at most 8 decimal places.
            account_ids: The accounts, subscriptions, projects or clusters whose savings findings the view
                lists, as a finding's `accountId` names them, whatever the casing. Null counts every account.
                Left out, they stay as they are. At most 50.
            regions: The regions whose savings findings the view lists, as a finding's `region` names them,
                whatever the casing. Null counts every region, and findings without one. Left out, they stay
                as they are. At most 50, each named once and of 1 to 256 characters.
            found_within_days: How many days back the view lists savings findings from, by the UTC day each
                was found, today included. Null counts every finding. Left out, it stays as it is. From 1 to
                365.
            owner_segment_id: The segment whose savings findings the view lists, without those assigned to
                another owner. It takes the place of `owner_name` and `without_owner`. Null removes it. Left
                out, it stays as it is.
            owner_name: The assigned owner whose savings findings the view lists, whatever the casing. It
                takes the place of `owner_segment_id` and `without_owner`. Null removes it. Left out, it stays
                as it is. Spaces around it are dropped, and it cannot be blank. At most 200 characters.
            without_owner: Whether the view lists only savings findings that have neither an assigned owner
                nor a segment. `true` takes the place of `owner_segment_id` and `owner_name`, and `false`
                leaves them as they are. Left out, it stays as it is.
            efforts: The efforts of the savings findings the view lists: `low`, `medium` or `high`, each named
                once. Null counts every effort. Left out, they stay as they are.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(savings_view_id,),
            json=UpdateSavingsViewRequest(
                name=name,
                stage=stage,
                sources=sources,
                types=types,
                connection_ids=connection_ids,
                min_monthly_saving=min_monthly_saving,
                account_ids=account_ids,
                regions=regions,
                found_within_days=found_within_days,
                owner_segment_id=owner_segment_id,
                owner_name=owner_name,
                without_owner=without_owner,
                efforts=efforts,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncSavingsViewsResource(AsyncResource):
    """The operations of ``client.savings_views``."""

    async def create(
        self,
        *,
        name: str,
        stage: SavingsFindingStage | str,
        workspace_id: str | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Create savings view.

        Saves a set of savings queue filters as a named view of the workspace. Needs a token with
        `manageSavingsFindings` on the workspace.

        It sends `POST /v1/savings-views`.

        Args:
            name: The savings view's name. Spaces around it are dropped, and it cannot be blank. At most 200
                characters.
            stage: The stage of the savings queue the view opens: `toReview`, `inProgress`, `verified` or
                `closed`.
            workspace_id: The workspace to create the savings view in. Left out, it is the client's
                `workspace_id`.
            sources: Where the view's savings findings come from, such as `manual` for the workspace's own or
                `awsCostOptimizationHub`, each named once. Left out or null, every source counts.
            types: What the view's savings findings ask for, such as `rightsizing`, `idle` or
                `commitmentPurchase`, each named once. Left out or null, every kind counts.
            connection_ids: The connections whose savings findings the view lists, each one the workspace
                reads and named once. Left out or null, every connection counts. From 1 to 50.
            min_monthly_saving: The smallest estimated monthly saving the view lists, compared in each savings
                finding's own currency. Left out, every saving counts. 0 or more, below 10^20 and with at most
                8 decimal places.
            account_ids: The accounts, subscriptions, projects or clusters whose savings findings the view
                lists, as a finding's `accountId` names them, whatever the casing. Left out or null, every
                account counts. At most 50, each named once and of 1 to 256 characters.
            regions: The regions whose savings findings the view lists, as a finding's `region` names them,
                whatever the casing. Left out or null, every region counts, and so do findings without one. At
                most 50, each named once and of 1 to 256 characters.
            found_within_days: How many days back the view lists savings findings from, by the UTC day each
                was found, today included. Left out, every finding counts. From 1 to 365.
            owner_segment_id: The segment whose savings findings the view lists, without those assigned to
                another owner. Only one of `owner_segment_id`, `owner_name` and `without_owner` can be set.
            owner_name: The assigned owner whose savings findings the view lists, whatever the casing. Only
                one of `owner_segment_id`, `owner_name` and `without_owner` can be set. Spaces around it are
                dropped, and it cannot be blank. At most 200 characters.
            without_owner: Whether the view lists only savings findings that have neither an assigned owner
                nor a segment. Left out, it is `false`. Only one of `owner_segment_id`, `owner_name` and
                `without_owner` can be set.
            efforts: The efforts of the savings findings the view lists: `low`, `medium` or `high`, each named
                once. Left out or null, every effort counts.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateSavingsViewRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                stage=stage,
                sources=sources,
                types=types,
                connection_ids=connection_ids,
                min_monthly_saving=min_monthly_saving,
                account_ids=account_ids,
                regions=regions,
                found_within_days=found_within_days,
                owner_segment_id=owner_segment_id,
                owner_name=owner_name,
                without_owner=without_owner,
                efforts=efforts,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        savings_view_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete savings view.

        Deletes a savings view of the savings queue. The dashboard widgets that show it are deleted too. The
        savings findings it listed stay. Needs a token with `manageSavingsFindings` on the workspace.

        It sends `DELETE /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(savings_view_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        savings_view_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Get savings view.

        Returns a savings view of the workspace's savings queue. Needs a token with `viewSavingsFindings` on
        the workspace.

        It sends `GET /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(savings_view_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[SavingsView, SavingsViewPage]:
        """List savings views.

        Returns the workspace's savings views of the savings queue, by name. Needs a token with
        `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-views`.

        Args:
            workspace_id: The workspace whose savings views are listed. Left out, it is the client's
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
        savings_view_id: str,
        *,
        name: str | Unset = UNSET,
        stage: SavingsFindingStage | str | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsView:
        """Update savings view.

        Changes the fields the body names. A field left out keeps its value and null clears a filter. Each
        list is replaced whole and cannot be empty. The three owner filters are alternatives, so one with a
        value takes the place of the one the view has. Needs a token with `manageSavingsFindings` on the
        workspace.

        It sends `PATCH /v1/savings-views/{savingsViewId}`.

        Args:
            savings_view_id: The savings view's ID.
            name: The savings view's name. Spaces around it are dropped, and it cannot be blank. Left out, it
                stays as it is. At most 200 characters.
            stage: The stage of the savings queue the view opens: `toReview` holds the `open` savings
                findings, `inProgress` the `accepted` and `implemented` ones, `verified` the `verified` ones
                and `closed` the `declined` and `withdrawn` ones. Left out, it stays as it is.
            sources: Where the view's savings findings come from, such as `manual` for the workspace's own or
                `awsCostOptimizationHub`, each named once. Null counts every source. Left out, they stay as
                they are.
            types: What the view's savings findings ask for, such as `rightsizing`, `idle` or
                `commitmentPurchase`, each named once. Null counts every kind. Left out, they stay as they
                are.
            connection_ids: The connections whose savings findings the view lists, each named once. One the
                view does not name yet has to be one the workspace reads. Null counts every connection. Left
                out, they stay as they are. At most 50.
            min_monthly_saving: The smallest estimated monthly saving the view lists, compared in each savings
                finding's own currency. Null counts every saving. Left out, it stays as it is. 0 or more,
                below 10^20 and with at most 8 decimal places.
            account_ids: The accounts, subscriptions, projects or clusters whose savings findings the view
                lists, as a finding's `accountId` names them, whatever the casing. Null counts every account.
                Left out, they stay as they are. At most 50.
            regions: The regions whose savings findings the view lists, as a finding's `region` names them,
                whatever the casing. Null counts every region, and findings without one. Left out, they stay
                as they are. At most 50, each named once and of 1 to 256 characters.
            found_within_days: How many days back the view lists savings findings from, by the UTC day each
                was found, today included. Null counts every finding. Left out, it stays as it is. From 1 to
                365.
            owner_segment_id: The segment whose savings findings the view lists, without those assigned to
                another owner. It takes the place of `owner_name` and `without_owner`. Null removes it. Left
                out, it stays as it is.
            owner_name: The assigned owner whose savings findings the view lists, whatever the casing. It
                takes the place of `owner_segment_id` and `without_owner`. Null removes it. Left out, it stays
                as it is. Spaces around it are dropped, and it cannot be blank. At most 200 characters.
            without_owner: Whether the view lists only savings findings that have neither an assigned owner
                nor a segment. `true` takes the place of `owner_segment_id` and `owner_name`, and `false`
                leaves them as they are. Left out, it stays as it is.
            efforts: The efforts of the savings findings the view lists: `low`, `medium` or `high`, each named
                once. Null counts every effort. Left out, they stay as they are.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(savings_view_id,),
            json=UpdateSavingsViewRequest(
                name=name,
                stage=stage,
                sources=sources,
                types=types,
                connection_ids=connection_ids,
                min_monthly_saving=min_monthly_saving,
                account_ids=account_ids,
                regions=regions,
                found_within_days=found_within_days,
                owner_segment_id=owner_segment_id,
                owner_name=owner_name,
                without_owner=without_owner,
                efforts=efforts,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
