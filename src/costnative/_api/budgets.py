"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list, sent_day
from ..models.budget import Budget
from ..models.budget_alert_request import BudgetAlertRequest
from ..models.budget_grid import BudgetGrid
from ..models.budget_interval_unit import BudgetIntervalUnit
from ..models.budget_line_request import BudgetLineRequest
from ..models.budget_measure import BudgetMeasure
from ..models.budget_page import BudgetPage
from ..models.budget_period_request import BudgetPeriodRequest
from ..models.budget_version import BudgetVersion
from ..models.budget_version_detail import BudgetVersionDetail
from ..models.budget_version_page import BudgetVersionPage
from ..models.cost_basis import CostBasis
from ..models.create_budget_request import CreateBudgetRequest
from ..models.create_budget_version_request import CreateBudgetVersionRequest
from ..models.report_grouping_request import ReportGroupingRequest
from ..models.update_budget_request import UpdateBudgetRequest
from ..types import UNSET, Unset

_ACTIVATE_VERSION: Operation[Budget] = Operation(
    "budgets.activate_version",
    "POST",
    "/v1/budgets/{budgetId}/versions/{versionId}/activate",
    {200: Budget.from_dict},
    versioned=True,
)
_CREATE: Operation[Budget] = Operation(
    "budgets.create",
    "POST",
    "/v1/budgets",
    {201: Budget.from_dict},
    idempotent=True,
    versioned=True,
)
_CREATE_VERSION: Operation[BudgetVersionDetail] = Operation(
    "budgets.create_version",
    "POST",
    "/v1/budgets/{budgetId}/versions",
    {201: BudgetVersionDetail.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "budgets.delete", "DELETE", "/v1/budgets/{budgetId}", {}
)
_DELETE_VERSION: Operation[None] = Operation(
    "budgets.delete_version",
    "DELETE",
    "/v1/budgets/{budgetId}/versions/{versionId}",
    {},
)
_GET: Operation[Budget] = Operation(
    "budgets.get",
    "GET",
    "/v1/budgets/{budgetId}",
    {200: Budget.from_dict},
    versioned=True,
)
_GET_GRID: Operation[BudgetGrid] = Operation(
    "budgets.get_grid",
    "GET",
    "/v1/budgets/{budgetId}/grid",
    {200: BudgetGrid.from_dict},
    versioned=True,
)
_GET_VERSION: Operation[BudgetVersionDetail] = Operation(
    "budgets.get_version",
    "GET",
    "/v1/budgets/{budgetId}/versions/{versionId}",
    {200: BudgetVersionDetail.from_dict},
    versioned=True,
)
_LIST: Operation[BudgetPage] = Operation(
    "budgets.list", "GET", "/v1/budgets", {200: BudgetPage.from_dict}, largest_page=100
)
_LIST_VERSIONS: Operation[BudgetVersionPage] = Operation(
    "budgets.list_versions",
    "GET",
    "/v1/budgets/{budgetId}/versions",
    {200: BudgetVersionPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[Budget] = Operation(
    "budgets.update",
    "PATCH",
    "/v1/budgets/{budgetId}",
    {200: Budget.from_dict},
    versioned=True,
)


class BudgetsResource(Resource):
    """The operations of ``client.budgets``."""

    def activate_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Activate budget version.

        Copies a saved version's amounts into the budget and makes it the active version, so later amount
        edits rewrite it. A budget stores at most 6,000 line amounts, its lines times its periods, and a
        version that would store more is refused with 400. A fired threshold the new amounts no longer reach
        is armed again, as an amount edit does. The budget's spend needs viewCosts on the workspace, as
        reading it does. Needs a token with `updateBudget` on the workspace.

        It sends `POST /v1/budgets/{budgetId}/versions/{versionId}/activate`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _ACTIVATE_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        currency: None | str | Unset = UNSET,
        measure: BudgetMeasure | str | Unset = UNSET,
        usage_unit: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        interval_count: int | Unset = UNSET,
        interval_unit: BudgetIntervalUnit | str | Unset = UNSET,
        amount: decimal.Decimal | str | None | Unset = UNSET,
        periods: Sequence[BudgetPeriodRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        alerts: Sequence[BudgetAlertRequest | Mapping[str, Any]] | None | Unset = UNSET,
        segment_id: None | str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        split_by: None | ReportGroupingRequest | Mapping[str, Any] | Unset = UNSET,
        lines: Sequence[BudgetLineRequest | Mapping[str, Any]] | None | Unset = UNSET,
        is_open_ended: bool | Unset = UNSET,
        send_weekly_summary: bool | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Create budget.

        Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
        days, weeks, months or years, and one amount for every period or an amount per period, with optional
        alert thresholds on the spend so far or on the forecast for the period's end, and notification
        channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
        of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
        cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
        amounts, owning team and channels; everything else is each period's amount minus its lines. With
        isOpenEnded false the budget ends after its last stored period. A workspace or segment cost budget
        counts the costBasis chosen, effective when left out. Its spend, status and whether a threshold fired
        need viewCosts on the workspace: without it spendAvailability is restricted. Needs a token with
        `createBudget` on the workspace.

        It sends `POST /v1/budgets`.

        Args:
            name: The budget's name. From 1 to 200 characters, and it cannot contain `<script`.
            workspace_id: The workspace to create the budget in. Left out, it is the client's `workspace_id`.
            currency: The currency of the amounts, as an ISO 4217 code such as `USD`. A usage budget's amounts
                are quantities, which no currency applies to. Left out, it is the currency the workspace shows
                its cost in. Cost that no exchange rate converts to it does not count, and the budget's
                `unconverted` names that cost.
            measure: What the amounts count: `cost` in `currency`, or `usage`, a quantity of `usageUnit` in
                the cost report `cost_report_id` names. It cannot change later. Left out, it is `cost`.
            usage_unit: The unit a usage budget counts, spelled as on the provider's bill, such as `Tokens` or
                `GPU-Hours`. Usage in any other unit does not count. Required for `usage`, refused for `cost`.
                At most 64 characters.
            cost_basis: Which cost the budget counts: `billed`, `effective`, `list` or `contracted`. Left out,
                it is `effective`. Refused for a budget on a cost report, which counts the report's own
                choice, and for a usage budget.
            start_date: The first day of the first period, on or before 2100-12-31. A day so far back that the
                budget would pass 1000 periods by today is refused. Left out, it is today in the workspace's
                calendar, so a monthly budget made on the 27th runs from the 27th to the 26th. For calendar
                months, give the first of a month.
            interval_count: How many of `interval_unit` each period lasts, so a quarter is 3 months. Left out,
                it is `1`. From 1 to 366.
            interval_unit: The unit a period's length is counted in: `day`, `week`, `month` or `year`. Left
                out, it is `month`.
            amount: One amount for every period, from the first through the one after today's. Give this or
                `periods`, or both when every period has this amount. More than 0, below 10^16 and with at
                most two decimals.
            periods: An amount for each period, in order from the first and without a gap. Give this or
                `amount`, or both when every period has that amount. At most 1000, and none may start after
                2100-12-31.
            alerts: The alert thresholds. A percent can stand once for the spend and once for the forecast.
                Left out, the budget alerts at 50, 80 and 100 percent of the amount spent. An empty list is
                refused.
            segment_id: The segment whose cost the budget counts. Left out, and without a `cost_report_id`, it
                counts all of the workspace's cost.
            cost_report_id: The cost report whose cost the budget counts, with the report's filter and
                settings. Give this or `segment_id`, not both. A cost report can have one cost budget and one
                usage budget. Required for a usage budget.
            split_by: The dimension the budget's lines divide its cost by. Required with `lines`, and refused
                for a usage budget.
            lines: The budget's lines, each for one value of `split_by`. Together they cannot be more than a
                period's amount, and what they leave is the budget for everything else. At most 50, and at
                most 6000 amounts in all, which is the number of lines times the number of periods.
            is_open_ended: Whether the last period's amount goes on for the periods after it. With `false` the
                budget ends with its last period. Left out, it is `true`.
            send_weekly_summary: Whether the notification channels of the budget's alerts and lines get a
                summary of where it stands every Monday from 08:00 in the workspace's time zone. A channel
                gets one message for all its budgets. Left out, it is `false`.
            message_note: A note for the message a crossed threshold sends, on one line. Spaces around it are
                removed. Everyone who reads the channel sees it. Left out, there is none. At most 300
                characters.
            notify_user_id: The member the message of a crossed threshold names, and mentions in Slack when
                they linked their account. They have to be able to see the workspace. Left out, it names
                nobody.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateBudgetRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                currency=currency,
                measure=measure,
                usage_unit=usage_unit,
                cost_basis=cost_basis,
                start_date=start_date,
                interval_count=interval_count,
                interval_unit=interval_unit,
                amount=amount,
                periods=as_list(periods),
                alerts=as_list(alerts),
                segment_id=segment_id,
                cost_report_id=cost_report_id,
                split_by=split_by,
                lines=as_list(lines),
                is_open_ended=is_open_ended,
                send_weekly_summary=send_weekly_summary,
                message_note=message_note,
                notify_user_id=notify_user_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def create_version(
        self,
        budget_id: str,
        *,
        name: str,
        if_match: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetVersionDetail:
        """Create budget version.

        Saves the budget's amounts as they stand, its periods and its lines', as a named version, and returns
        that version. It keeps its amounts until it is activated; the active version, if any, stays active. A
        budget holds at most 12 versions, which List budget versions answers. Needs a token with
        `updateBudget` on the workspace.

        It sends `POST /v1/budgets/{budgetId}/versions`.

        Args:
            budget_id: The budget's ID.
            name: The version's name. The budget cannot have another version of that name, whatever its
                casing. Spaces around it are removed. From 1 to 100 characters.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE_VERSION,
            ids=(budget_id,),
            json=CreateBudgetVersionRequest(name=name).to_dict(),
            if_match=if_match,
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        budget_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete budget.

        Deletes a budget and its alert configuration. Needs a token with `deleteBudget` on the workspace.

        It sends `DELETE /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(budget_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def delete_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete budget version.

        Deletes a saved version; the budget's amounts stay as they are, even when the version was the active
        one. Needs a token with `updateBudget` on the workspace.

        It sends `DELETE /v1/budgets/{budgetId}/versions/{versionId}`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        budget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Get budget.

        Returns a specific budget with current spend. Its spend, status and whether a threshold fired need
        viewCosts on the workspace: without it spendAvailability is restricted. Needs a token with
        `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(budget_id,), timeout=timeout, response_info=response_info
        )

    def get_grid(
        self,
        budget_id: str,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        period_count: int | Unset = UNSET,
        budget_version_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetGrid:
        """Get budget grid.

        Returns a cost budget's budget, actual spend through today, forecast and variance for its total, each
        line and everything else, for up to 12 periods, in the live amounts or a saved version's. The forecast
        is the total's alone, for the current period and later ones ending within six months, and its two
        bounds hold about four of five outcomes; more than three months ahead they are a rough guide. The
        actual cost, forecast and variance need viewCosts on the workspace: without it they are null and
        spendAvailability is restricted. A usage budget has no grid and is refused with 400. Without startDate
        it shows the latest periods, none of a budget that ended more than six periods ago. Needs a token with
        `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/grid`.

        Args:
            budget_id: The budget's ID.
            start_date: A day in the first period shown; omitted starts six periods before the current one.
            period_count: How many periods to show, 1 to 12.
            budget_version_id: A saved version whose amounts the budget column shows; omitted shows the live
                ones.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_GRID,
            ids=(budget_id,),
            query={
                "startDate": sent_day("start_date", start_date),
                "periodCount": period_count,
                "budgetVersionId": budget_version_id,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetVersionDetail:
        """Get budget version.

        Returns a saved version with the amounts it keeps, its periods and its lines', which activating it
        copies into the budget. Needs a token with `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/versions/{versionId}`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Budget, BudgetPage]:
        """List budgets.

        Returns all budgets, newest first, optionally filtered by workspace. A budget's spend, status and
        whether a threshold fired need viewCosts on its workspace: without it spendAvailability is restricted.
        Needs a token with `viewBudgets`; a workspace token lists its own workspace only.

        It sends `GET /v1/budgets`.

        Args:
            workspace_id: Only the budgets of this workspace. Left out, it is the client's `workspace_id`, and
                without one those of every workspace the token can view.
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
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_versions(
        self,
        budget_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[BudgetVersion, BudgetVersionPage]:
        """List budget versions.

        Returns the saved versions of the budget's amounts, oldest first. Get budget version answers the
        amounts of one. Needs a token with `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/versions`.

        Args:
            budget_id: The budget's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_VERSIONS, {"page": page, "limit": limit}, (budget_id,), timeout
            ),
        )

    def update(
        self,
        budget_id: str,
        *,
        name: str | Unset = UNSET,
        amount: decimal.Decimal | str | None | Unset = UNSET,
        periods: Sequence[BudgetPeriodRequest | Mapping[str, Any]] | Unset = UNSET,
        segment_id: None | str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        usage_unit: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        alerts: Sequence[BudgetAlertRequest | Mapping[str, Any]] | Unset = UNSET,
        split_by: None | ReportGroupingRequest | Mapping[str, Any] | Unset = UNSET,
        lines: Sequence[BudgetLineRequest | Mapping[str, Any]] | Unset = UNSET,
        is_open_ended: bool | Unset = UNSET,
        send_weekly_summary: bool | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Update budget.

        Changes the fields the body names, in place. A field left out keeps its value. A null segmentId or
        costReportId returns the budget to the whole workspace, a null splitBy removes the split with every
        line, empty lines remove them all, and a null messageNote or notifyUserId removes it. The workspace,
        currency, start date, cadence and measure are fixed once created, and a usage budget keeps a cost
        report. Alerts replace the thresholds: one kept at the same percent and basis keeps whether it fired
        this period. Lines replace the lines by value: a kept value keeps whether it fired this period and its
        amounts in saved versions. Its spend, status and whether a threshold fired need viewCosts on the
        workspace: without it spendAvailability is restricted. Needs a token with `updateBudget` on the
        workspace.

        It sends `PATCH /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            name: The budget's name. Left out, it stays as it is. From 1 to 200 characters, without `<script`.
            amount: One amount for every period. Give this or `periods`, or both when every period has this
                amount. Null is taken only when the periods have different amounts, and changes nothing. Left
                out, the amounts stay as they are. More than 0, below 10^16 and with at most two decimals.
            periods: An amount for each period, in place of the current ones, in order from the first and
                without a gap. The start date and the length of a period cannot change. Left out, they stay as
                they are. At most 1000, and none may start after 2100-12-31.
            segment_id: The segment whose cost the budget counts from now on, in place of what it counts now.
                Null makes a budget on a segment count all of the workspace's cost. Left out, that stays as it
                is. Refused beside a `cost_report_id`.
            cost_report_id: The cost report whose cost the budget counts from now on, in place of what it
                counts now. A cost report can have one cost budget and one usage budget. Null makes a budget
                on a cost report count all of the workspace's cost, which a usage budget refuses. Left out,
                that stays as it is.
            usage_unit: The unit a usage budget counts from now on. The amounts stay as they are. Left out, it
                stays as it is. Refused for a cost budget, whose null is taken. From 1 to 64 characters.
            cost_basis: Which cost the budget counts from now on: `billed`, `effective`, `list` or
                `contracted`. Left out, it stays as it is. Refused for a budget on a cost report and for a
                usage budget, whose null is taken.
            alerts: The alert thresholds, in place of the current ones. One that stays keeps its channels
                unless it names others, and alerts again in this period only when the change puts the spend
                back under it. Left out, they stay as they are.
            split_by: The dimension the budget's lines divide its cost by. Another dimension than the current
                one removes the lines unless `lines` gives new ones. Null removes the split and every line. It
                is replaced whole, since its fields depend on each other, so send all of it. Left out, it
                stays as it is.
            lines: The budget's lines, in place of the current ones. A line with the same value alerts again
                in this period only when the change puts its spend back under a threshold. An empty list
                removes them all and keeps the split. Left out, they stay as they are. At most 50, and at most
                6000 amounts in all, which is the number of lines times the number of periods.
            is_open_ended: Whether the last period's amount goes on for the periods after it. With `false` the
                budget ends with its last period. Left out, it stays as it is.
            send_weekly_summary: Whether the notification channels of the budget's alerts and lines get a
                summary of where it stands every Monday from 08:00 in the workspace's time zone. Left out, it
                stays as it is.
            message_note: A note for the message a crossed threshold sends, on one line. Spaces around it are
                removed. Null removes it. Left out, it stays as it is. At most 300 characters.
            notify_user_id: The member the message of a crossed threshold names, and mentions in Slack when
                they linked their account. They have to be able to see the workspace. Null names nobody. Left
                out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(budget_id,),
            json=UpdateBudgetRequest(
                name=name,
                amount=amount,
                periods=as_list(periods),
                segment_id=segment_id,
                cost_report_id=cost_report_id,
                usage_unit=usage_unit,
                cost_basis=cost_basis,
                alerts=as_list(alerts),
                split_by=split_by,
                lines=as_list(lines),
                is_open_ended=is_open_ended,
                send_weekly_summary=send_weekly_summary,
                message_note=message_note,
                notify_user_id=notify_user_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncBudgetsResource(AsyncResource):
    """The operations of ``client.budgets``."""

    async def activate_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Activate budget version.

        Copies a saved version's amounts into the budget and makes it the active version, so later amount
        edits rewrite it. A budget stores at most 6,000 line amounts, its lines times its periods, and a
        version that would store more is refused with 400. A fired threshold the new amounts no longer reach
        is armed again, as an amount edit does. The budget's spend needs viewCosts on the workspace, as
        reading it does. Needs a token with `updateBudget` on the workspace.

        It sends `POST /v1/budgets/{budgetId}/versions/{versionId}/activate`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _ACTIVATE_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        currency: None | str | Unset = UNSET,
        measure: BudgetMeasure | str | Unset = UNSET,
        usage_unit: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        interval_count: int | Unset = UNSET,
        interval_unit: BudgetIntervalUnit | str | Unset = UNSET,
        amount: decimal.Decimal | str | None | Unset = UNSET,
        periods: Sequence[BudgetPeriodRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        alerts: Sequence[BudgetAlertRequest | Mapping[str, Any]] | None | Unset = UNSET,
        segment_id: None | str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        split_by: None | ReportGroupingRequest | Mapping[str, Any] | Unset = UNSET,
        lines: Sequence[BudgetLineRequest | Mapping[str, Any]] | None | Unset = UNSET,
        is_open_ended: bool | Unset = UNSET,
        send_weekly_summary: bool | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Create budget.

        Creates a budget over a workspace, a segment or a saved cost report: a start date, a cadence of N
        days, weeks, months or years, and one amount for every period or an amount per period, with optional
        alert thresholds on the spend so far or on the forecast for the period's end, and notification
        channels. A usage budget (measure usage) counts one usage unit on a saved cost report's rows instead
        of money, and takes no forecast threshold; a report holds at most one cost and one usage budget. A
        cost budget can split by one cost dimension into up to 50 lines, each one value of it with its own
        amounts, owning team and channels; everything else is each period's amount minus its lines. With
        isOpenEnded false the budget ends after its last stored period. A workspace or segment cost budget
        counts the costBasis chosen, effective when left out. Its spend, status and whether a threshold fired
        need viewCosts on the workspace: without it spendAvailability is restricted. Needs a token with
        `createBudget` on the workspace.

        It sends `POST /v1/budgets`.

        Args:
            name: The budget's name. From 1 to 200 characters, and it cannot contain `<script`.
            workspace_id: The workspace to create the budget in. Left out, it is the client's `workspace_id`.
            currency: The currency of the amounts, as an ISO 4217 code such as `USD`. A usage budget's amounts
                are quantities, which no currency applies to. Left out, it is the currency the workspace shows
                its cost in. Cost that no exchange rate converts to it does not count, and the budget's
                `unconverted` names that cost.
            measure: What the amounts count: `cost` in `currency`, or `usage`, a quantity of `usageUnit` in
                the cost report `cost_report_id` names. It cannot change later. Left out, it is `cost`.
            usage_unit: The unit a usage budget counts, spelled as on the provider's bill, such as `Tokens` or
                `GPU-Hours`. Usage in any other unit does not count. Required for `usage`, refused for `cost`.
                At most 64 characters.
            cost_basis: Which cost the budget counts: `billed`, `effective`, `list` or `contracted`. Left out,
                it is `effective`. Refused for a budget on a cost report, which counts the report's own
                choice, and for a usage budget.
            start_date: The first day of the first period, on or before 2100-12-31. A day so far back that the
                budget would pass 1000 periods by today is refused. Left out, it is today in the workspace's
                calendar, so a monthly budget made on the 27th runs from the 27th to the 26th. For calendar
                months, give the first of a month.
            interval_count: How many of `interval_unit` each period lasts, so a quarter is 3 months. Left out,
                it is `1`. From 1 to 366.
            interval_unit: The unit a period's length is counted in: `day`, `week`, `month` or `year`. Left
                out, it is `month`.
            amount: One amount for every period, from the first through the one after today's. Give this or
                `periods`, or both when every period has this amount. More than 0, below 10^16 and with at
                most two decimals.
            periods: An amount for each period, in order from the first and without a gap. Give this or
                `amount`, or both when every period has that amount. At most 1000, and none may start after
                2100-12-31.
            alerts: The alert thresholds. A percent can stand once for the spend and once for the forecast.
                Left out, the budget alerts at 50, 80 and 100 percent of the amount spent. An empty list is
                refused.
            segment_id: The segment whose cost the budget counts. Left out, and without a `cost_report_id`, it
                counts all of the workspace's cost.
            cost_report_id: The cost report whose cost the budget counts, with the report's filter and
                settings. Give this or `segment_id`, not both. A cost report can have one cost budget and one
                usage budget. Required for a usage budget.
            split_by: The dimension the budget's lines divide its cost by. Required with `lines`, and refused
                for a usage budget.
            lines: The budget's lines, each for one value of `split_by`. Together they cannot be more than a
                period's amount, and what they leave is the budget for everything else. At most 50, and at
                most 6000 amounts in all, which is the number of lines times the number of periods.
            is_open_ended: Whether the last period's amount goes on for the periods after it. With `false` the
                budget ends with its last period. Left out, it is `true`.
            send_weekly_summary: Whether the notification channels of the budget's alerts and lines get a
                summary of where it stands every Monday from 08:00 in the workspace's time zone. A channel
                gets one message for all its budgets. Left out, it is `false`.
            message_note: A note for the message a crossed threshold sends, on one line. Spaces around it are
                removed. Everyone who reads the channel sees it. Left out, there is none. At most 300
                characters.
            notify_user_id: The member the message of a crossed threshold names, and mentions in Slack when
                they linked their account. They have to be able to see the workspace. Left out, it names
                nobody.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateBudgetRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                currency=currency,
                measure=measure,
                usage_unit=usage_unit,
                cost_basis=cost_basis,
                start_date=start_date,
                interval_count=interval_count,
                interval_unit=interval_unit,
                amount=amount,
                periods=as_list(periods),
                alerts=as_list(alerts),
                segment_id=segment_id,
                cost_report_id=cost_report_id,
                split_by=split_by,
                lines=as_list(lines),
                is_open_ended=is_open_ended,
                send_weekly_summary=send_weekly_summary,
                message_note=message_note,
                notify_user_id=notify_user_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def create_version(
        self,
        budget_id: str,
        *,
        name: str,
        if_match: str | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetVersionDetail:
        """Create budget version.

        Saves the budget's amounts as they stand, its periods and its lines', as a named version, and returns
        that version. It keeps its amounts until it is activated; the active version, if any, stays active. A
        budget holds at most 12 versions, which List budget versions answers. Needs a token with
        `updateBudget` on the workspace.

        It sends `POST /v1/budgets/{budgetId}/versions`.

        Args:
            budget_id: The budget's ID.
            name: The version's name. The budget cannot have another version of that name, whatever its
                casing. Spaces around it are removed. From 1 to 100 characters.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE_VERSION,
            ids=(budget_id,),
            json=CreateBudgetVersionRequest(name=name).to_dict(),
            if_match=if_match,
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        budget_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete budget.

        Deletes a budget and its alert configuration. Needs a token with `deleteBudget` on the workspace.

        It sends `DELETE /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(budget_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete budget version.

        Deletes a saved version; the budget's amounts stay as they are, even when the version was the active
        one. Needs a token with `updateBudget` on the workspace.

        It sends `DELETE /v1/budgets/{budgetId}/versions/{versionId}`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        budget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Get budget.

        Returns a specific budget with current spend. Its spend, status and whether a threshold fired need
        viewCosts on the workspace: without it spendAvailability is restricted. Needs a token with
        `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(budget_id,), timeout=timeout, response_info=response_info
        )

    async def get_grid(
        self,
        budget_id: str,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        period_count: int | Unset = UNSET,
        budget_version_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetGrid:
        """Get budget grid.

        Returns a cost budget's budget, actual spend through today, forecast and variance for its total, each
        line and everything else, for up to 12 periods, in the live amounts or a saved version's. The forecast
        is the total's alone, for the current period and later ones ending within six months, and its two
        bounds hold about four of five outcomes; more than three months ahead they are a rough guide. The
        actual cost, forecast and variance need viewCosts on the workspace: without it they are null and
        spendAvailability is restricted. A usage budget has no grid and is refused with 400. Without startDate
        it shows the latest periods, none of a budget that ended more than six periods ago. Needs a token with
        `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/grid`.

        Args:
            budget_id: The budget's ID.
            start_date: A day in the first period shown; omitted starts six periods before the current one.
            period_count: How many periods to show, 1 to 12.
            budget_version_id: A saved version whose amounts the budget column shows; omitted shows the live
                ones.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_GRID,
            ids=(budget_id,),
            query={
                "startDate": sent_day("start_date", start_date),
                "periodCount": period_count,
                "budgetVersionId": budget_version_id,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get_version(
        self,
        budget_id: str,
        version_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BudgetVersionDetail:
        """Get budget version.

        Returns a saved version with the amounts it keeps, its periods and its lines', which activating it
        copies into the budget. Needs a token with `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/versions/{versionId}`.

        Args:
            budget_id: The budget's ID.
            version_id: The version's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_VERSION,
            ids=(
                budget_id,
                version_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Budget, BudgetPage]:
        """List budgets.

        Returns all budgets, newest first, optionally filtered by workspace. A budget's spend, status and
        whether a threshold fired need viewCosts on its workspace: without it spendAvailability is restricted.
        Needs a token with `viewBudgets`; a workspace token lists its own workspace only.

        It sends `GET /v1/budgets`.

        Args:
            workspace_id: Only the budgets of this workspace. Left out, it is the client's `workspace_id`, and
                without one those of every workspace the token can view.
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
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_versions(
        self,
        budget_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[BudgetVersion, BudgetVersionPage]:
        """List budget versions.

        Returns the saved versions of the budget's amounts, oldest first. Get budget version answers the
        amounts of one. Needs a token with `viewBudgets` on the workspace.

        It sends `GET /v1/budgets/{budgetId}/versions`.

        Args:
            budget_id: The budget's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_VERSIONS, {"page": page, "limit": limit}, (budget_id,), timeout
            ),
        )

    async def update(
        self,
        budget_id: str,
        *,
        name: str | Unset = UNSET,
        amount: decimal.Decimal | str | None | Unset = UNSET,
        periods: Sequence[BudgetPeriodRequest | Mapping[str, Any]] | Unset = UNSET,
        segment_id: None | str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        usage_unit: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        alerts: Sequence[BudgetAlertRequest | Mapping[str, Any]] | Unset = UNSET,
        split_by: None | ReportGroupingRequest | Mapping[str, Any] | Unset = UNSET,
        lines: Sequence[BudgetLineRequest | Mapping[str, Any]] | Unset = UNSET,
        is_open_ended: bool | Unset = UNSET,
        send_weekly_summary: bool | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Budget:
        """Update budget.

        Changes the fields the body names, in place. A field left out keeps its value. A null segmentId or
        costReportId returns the budget to the whole workspace, a null splitBy removes the split with every
        line, empty lines remove them all, and a null messageNote or notifyUserId removes it. The workspace,
        currency, start date, cadence and measure are fixed once created, and a usage budget keeps a cost
        report. Alerts replace the thresholds: one kept at the same percent and basis keeps whether it fired
        this period. Lines replace the lines by value: a kept value keeps whether it fired this period and its
        amounts in saved versions. Its spend, status and whether a threshold fired need viewCosts on the
        workspace: without it spendAvailability is restricted. Needs a token with `updateBudget` on the
        workspace.

        It sends `PATCH /v1/budgets/{budgetId}`.

        Args:
            budget_id: The budget's ID.
            name: The budget's name. Left out, it stays as it is. From 1 to 200 characters, without `<script`.
            amount: One amount for every period. Give this or `periods`, or both when every period has this
                amount. Null is taken only when the periods have different amounts, and changes nothing. Left
                out, the amounts stay as they are. More than 0, below 10^16 and with at most two decimals.
            periods: An amount for each period, in place of the current ones, in order from the first and
                without a gap. The start date and the length of a period cannot change. Left out, they stay as
                they are. At most 1000, and none may start after 2100-12-31.
            segment_id: The segment whose cost the budget counts from now on, in place of what it counts now.
                Null makes a budget on a segment count all of the workspace's cost. Left out, that stays as it
                is. Refused beside a `cost_report_id`.
            cost_report_id: The cost report whose cost the budget counts from now on, in place of what it
                counts now. A cost report can have one cost budget and one usage budget. Null makes a budget
                on a cost report count all of the workspace's cost, which a usage budget refuses. Left out,
                that stays as it is.
            usage_unit: The unit a usage budget counts from now on. The amounts stay as they are. Left out, it
                stays as it is. Refused for a cost budget, whose null is taken. From 1 to 64 characters.
            cost_basis: Which cost the budget counts from now on: `billed`, `effective`, `list` or
                `contracted`. Left out, it stays as it is. Refused for a budget on a cost report and for a
                usage budget, whose null is taken.
            alerts: The alert thresholds, in place of the current ones. One that stays keeps its channels
                unless it names others, and alerts again in this period only when the change puts the spend
                back under it. Left out, they stay as they are.
            split_by: The dimension the budget's lines divide its cost by. Another dimension than the current
                one removes the lines unless `lines` gives new ones. Null removes the split and every line. It
                is replaced whole, since its fields depend on each other, so send all of it. Left out, it
                stays as it is.
            lines: The budget's lines, in place of the current ones. A line with the same value alerts again
                in this period only when the change puts its spend back under a threshold. An empty list
                removes them all and keeps the split. Left out, they stay as they are. At most 50, and at most
                6000 amounts in all, which is the number of lines times the number of periods.
            is_open_ended: Whether the last period's amount goes on for the periods after it. With `false` the
                budget ends with its last period. Left out, it stays as it is.
            send_weekly_summary: Whether the notification channels of the budget's alerts and lines get a
                summary of where it stands every Monday from 08:00 in the workspace's time zone. Left out, it
                stays as it is.
            message_note: A note for the message a crossed threshold sends, on one line. Spaces around it are
                removed. Null removes it. Left out, it stays as it is. At most 300 characters.
            notify_user_id: The member the message of a crossed threshold names, and mentions in Slack when
                they linked their account. They have to be able to see the workspace. Null names nobody. Left
                out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(budget_id,),
            json=UpdateBudgetRequest(
                name=name,
                amount=amount,
                periods=as_list(periods),
                segment_id=segment_id,
                cost_report_id=cost_report_id,
                usage_unit=usage_unit,
                cost_basis=cost_basis,
                alerts=as_list(alerts),
                split_by=split_by,
                lines=as_list(lines),
                is_open_ended=is_open_ended,
                send_weekly_summary=send_weekly_summary,
                message_note=message_note,
                notify_user_id=notify_user_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
