"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.calculation_data import CalculationData
from ..models.chart_axis import ChartAxis
from ..models.chart_type import ChartType
from ..models.chart_values import ChartValues
from ..models.cost_report import CostReport
from ..models.cost_report_calculation_request import CostReportCalculationRequest
from ..models.cost_report_data import CostReportData
from ..models.cost_report_page import CostReportPage
from ..models.cost_report_recorded_month import CostReportRecordedMonth
from ..models.cost_report_recorded_month_summary import CostReportRecordedMonthSummary
from ..models.cost_report_recorded_month_summary_page import (
    CostReportRecordedMonthSummaryPage,
)
from ..models.cost_report_settings_request import CostReportSettingsRequest
from ..models.cost_report_sql import CostReportSql
from ..models.create_cost_report_request import CreateCostReportRequest
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.object_access import ObjectAccess
from ..models.object_grant_entry import ObjectGrantEntry
from ..models.preview_cost_report_request import PreviewCostReportRequest
from ..models.report_grouping_request import ReportGroupingRequest
from ..models.set_object_access_request import SetObjectAccessRequest
from ..models.sql_dialect import SqlDialect
from ..models.update_cost_report_request import UpdateCostReportRequest
from ..models.update_cost_report_settings_request import UpdateCostReportSettingsRequest
from ..types import UNSET, Unset

_CREATE: Operation[CostReport] = Operation(
    "cost_reports.create",
    "POST",
    "/v1/cost-reports",
    {201: CostReport.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "cost_reports.delete", "DELETE", "/v1/cost-reports/{costReportId}", {}
)
_GET: Operation[CostReport] = Operation(
    "cost_reports.get",
    "GET",
    "/v1/cost-reports/{costReportId}",
    {200: CostReport.from_dict},
    versioned=True,
)
_GET_ACCESS: Operation[ObjectAccess] = Operation(
    "cost_reports.get_access",
    "GET",
    "/v1/cost-reports/{costReportId}/access",
    {200: ObjectAccess.from_dict},
)
_GET_CALCULATION_DATA: Operation[CalculationData] = Operation(
    "cost_reports.get_calculation_data",
    "GET",
    "/v1/cost-reports/{costReportId}/calculations/{calculationId}/data",
    {200: CalculationData.from_dict},
)
_GET_DATA: Operation[CostReportData] = Operation(
    "cost_reports.get_data",
    "GET",
    "/v1/cost-reports/{costReportId}/data",
    {200: CostReportData.from_dict},
)
_GET_RECORDED_MONTH: Operation[CostReportRecordedMonth] = Operation(
    "cost_reports.get_recorded_month",
    "GET",
    "/v1/cost-reports/{costReportId}/recorded-months/{month}",
    {200: CostReportRecordedMonth.from_dict},
)
_GET_SQL: Operation[CostReportSql] = Operation(
    "cost_reports.get_sql",
    "GET",
    "/v1/cost-reports/{costReportId}/sql",
    {200: CostReportSql.from_dict},
)
_LIST: Operation[CostReportPage] = Operation(
    "cost_reports.list",
    "GET",
    "/v1/cost-reports",
    {200: CostReportPage.from_dict},
    largest_page=100,
)
_LIST_RECORDED_MONTHS: Operation[CostReportRecordedMonthSummaryPage] = Operation(
    "cost_reports.list_recorded_months",
    "GET",
    "/v1/cost-reports/{costReportId}/recorded-months",
    {200: CostReportRecordedMonthSummaryPage.from_dict},
    largest_page=100,
)
_PREVIEW: Operation[CostReportData] = Operation(
    "cost_reports.preview",
    "POST",
    "/v1/cost-reports/preview",
    {200: CostReportData.from_dict},
)
_SET_ACCESS: Operation[ObjectAccess] = Operation(
    "cost_reports.set_access",
    "PUT",
    "/v1/cost-reports/{costReportId}/access",
    {200: ObjectAccess.from_dict},
)
_UPDATE: Operation[CostReport] = Operation(
    "cost_reports.update",
    "PATCH",
    "/v1/cost-reports/{costReportId}",
    {200: CostReport.from_dict},
    versioned=True,
)


class CostReportsResource(Resource):
    """The operations of ``client.cost_reports``."""

    def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | None | Unset = UNSET,
        settings: CostReportSettingsRequest | Mapping[str, Any] | None | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Create cost report.

        Creates a new cost report configuration. Needs a token with `createCostReport` on the workspace.

        It sends `POST /v1/cost-reports`.

        Args:
            name: The cost report's name. At most 200 characters.
            workspace_id: The workspace to create the cost report in. Left out, it is the client's
                `workspace_id`.
            folder_id: The folder to keep the cost report in. Left out, it is in no folder.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            group_by: The dimensions the cost is split by, in order. Left out, it is split by `serviceName`,
                and an empty list shows one total. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. Left out, it is the workspace's default window.
            start_date: The first day of a custom window. Required with `custom`, refused with a named window.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named window. Not before `start_date`, and at most 2100-12-31.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. `waterfall` needs a
                comparison. Left out, it is `stackedBar`.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`).
                `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left
                out, it is `date`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. A chart that cannot draw shares draws amounts. Left out, it is `amount`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with. It has no forecast,
                so a forecast that is only the workspace's default is turned off. Left out, it is the
                workspace's default, or `day` where a count, a unit cost, the group axis or a drawn
                calculation rules out a running total, and where the window rules out `hour`. A formula, a
                shifted series or a budget series needs a bin other than `cumulative`.
            settings: What the report counts and shows beside its window and groups. A setting left out takes
                the workspace's default.
            saved_filter_id: The saved filter the report is read through, on top of its own filter and its
                folders'. A later change to the saved filter changes the report too.
            calculations: The workspace's calculations the report shows over its own cost, in the order of its
                headline figures. Each is listed once. At most one is drawn on the chart, and none beside a
                unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis
                takes every series but a budget or a `cost` series that measures `cost`, both beside a report
                that measures `cost`. At most 5.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateCostReportRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                folder_id=folder_id,
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        cost_report_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost report.

        Deletes a cost report, removes the dashboard widgets that show it and turns off its report schedules.
        Refused with 409 in_use, naming the budgets, while a budget measures it, and with 422 for the
        workspace's default report. Needs a token with `deleteCostReport` on the workspace.

        It sends `DELETE /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(cost_report_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        cost_report_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Get cost report.

        Returns a specific cost report configuration. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(cost_report_id,), timeout=timeout, response_info=response_info
        )

    def get_access(
        self,
        cost_report_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get cost report access.

        Returns whether the cost report is restricted and who its grants name. A restricted cost report is
        reached only by the members, teams or organization a grant names, at Can view, Can edit or Can manage,
        and by the organization's Owners and service tokens; workspace access still bounds every grant. Needs
        Can manage on the cost report. Needs a token with `updateCostReport` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/access`.

        Args:
            cost_report_id: The cost report's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_ACCESS,
            ids=(cost_report_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_calculation_data(
        self,
        cost_report_id: str,
        calculation_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CalculationData:
        """Get calculation data.

        Returns one calculation over a cost report's own rows, in the report's window and bin, whether or not
        the report shows it: each input sums the rows the report reads narrowed by its filter. When this token
        may not read an input, `error_message` says so and there is no figure. The read itself does not fail.
        Needs a token with `viewCosts` and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/calculations/{calculationId}/data`.

        Args:
            cost_report_id: The cost report's ID.
            calculation_id: The calculation's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_CALCULATION_DATA,
            ids=(
                cost_report_id,
                calculation_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def get_data(
        self,
        cost_report_id: str,
        *,
        include_estimates: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Get cost report data.

        Returns the computed cost data for a saved report, with the calculations it reads: the read for a
        report's figures as they are now. A breakdown row's `percent` is its share of the window's total cost;
        with conversion off over several currencies, of the total in its own currency. With
        `includeEstimates=true`, each series group and breakdown row also carries `estimatedCost`, its
        unbilled-day estimates: each source billed by the month carries its last billed month's cost per day
        onto each later day up to yesterday until the next bill replaces them, and the summary carries their
        sum as `totalEstimatedCost`. They are read apart: `cost`, `percent`, `totalCost` and every comparison
        figure stay billed, a slice of estimates alone reads `cost` 0, and a slice with nothing estimated
        reads `estimatedCost` 0. With it, the combinations rank by billed and estimated cost together and the
        forecast counts the estimates as cost so far, so both can differ from the read without it. Omitted or
        false, the read is billed alone whatever `settings.showEstimates` says, and the response leaves both
        fields out. With it, `estimatedCost` is left out too when no source in the window has a day to
        estimate, as under `measure` `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or
        when, with the workspace's conversion off, an estimate is in a currency other than `totalCost`'s.
        Needs a token with `viewCosts` on the workspace for every report, `viewCostReports` too for a report
        that charts a business metric, and to read its calculations, which are left out without it, and
        `viewBudgets` too for a report that charts a budget.

        It sends `GET /v1/cost-reports/{costReportId}/data`.

        Args:
            cost_report_id: The cost report's ID.
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as each series group's and breakdown
                row's `estimatedCost` and the summary's `totalEstimatedCost`, and every other figure stays
                billed. With it, the combinations rank by billed and estimated cost together, so a slice of
                estimates alone can take a top series or row and fold a billed one into `isOther`, and the
                forecast counts the estimates as cost so far. The report's `settings.showEstimates`, which the
                console follows, does not decide it. These are not the cost-of-change estimates of
                `/v1/cost-estimates`. Omitted or false, the read is billed alone and the response carries
                neither field.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_DATA,
            ids=(cost_report_id,),
            query={"includeEstimates": include_estimates},
            timeout=timeout,
            response_info=response_info,
        )

    def get_recorded_month(
        self,
        cost_report_id: str,
        month: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportRecordedMonth:
        """Get a cost report's recorded month.

        Returns one month (YYYY-MM) the saved report recorded: what it measured, its total, currency,
        conversion notes and breakdown as the report read it on the record day, the cost the total leaves out
        because no exchange rate converted it (unconverted), the connections whose bill Costnative still
        re-reads for the month (connectionsReadAgain, each with the last day it does), and what has changed
        since (laterChanges): connections whose provider restated it after the record, allocation rules,
        segments and virtual tags created, changed or deleted after it, cost adjustments that changed its
        effective cost since (none in a report of billed cost), and whether the report's own definition
        changed. The live total is the report's own read of the month. 404 when the month was not recorded or
        lies before the plan's history. Needs a token with `viewCosts` and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/recorded-months/{month}`.

        Args:
            cost_report_id: The cost report's ID.
            month: The calendar month, `YYYY-MM`. Any other form is refused with 400.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_RECORDED_MONTH,
            ids=(
                cost_report_id,
                month,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def get_sql(
        self,
        cost_report_id: str,
        *,
        dialect: SqlDialect | str,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportSql:
        """Get cost report SQL.

        Returns the SQL behind a report, to rebuild its figures in your own warehouse, over the bucket
        export's FOCUS columns in one warehouse's syntax, reading `FROM focus_costs`, the table to replace
        with your own, for the window the report's data read resolves today. Amounts are summed per billing
        currency, and a virtual tag is read from the export's `x_VirtualTags` column. A report using a setting
        the export cannot express, such as a segment, or charting further series or a formula, gets no SQL and
        names each such setting in `unsupported`. The SQL is the report's own cost: its comparison, forecast,
        change points and calculations are not part of it. Needs a token with `viewCosts` on the workspace for
        every report, and `viewCostReports` too for a report that charts a business metric.

        It sends `GET /v1/cost-reports/{costReportId}/sql`.

        Args:
            cost_report_id: The cost report's ID.
            dialect: The warehouse whose syntax the SQL is written in.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_SQL,
            ids=(cost_report_id,),
            query={"dialect": dialect},
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostReport, CostReportPage]:
        """List cost reports.

        Returns a workspace's cost reports, or those of one folder. The workspace's default report comes
        first, then the newest. A restricted report this token may not open is left out. Needs a token with
        `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports`.

        Args:
            workspace_id: The workspace whose cost reports are listed. Left out, it is the client's
                `workspace_id`.
            folder_id: Lists only the cost reports filed directly in this folder.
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
                    "folderId": folder_id,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_recorded_months(
        self,
        cost_report_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostReportRecordedMonthSummary, CostReportRecordedMonthSummaryPage]:
        """List a cost report's recorded months.

        Returns the months the saved report recorded, to compare a closed month with what it reads now, newest
        first, within the plan's history: on its workspace's record day (`recordDay`, the 16th unless an Owner
        sets another) each saved report keeps a copy of the previous month, its total and breakdown as the
        report read it then: `totalCost` where the report measured cost, `totalQuantity` where it measured
        usage or a count. The live figures keep following the providers' corrections; the record never
        changes. It is a copy to read the report against, not a period lock. Needs a token with `viewCosts`
        and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/recorded-months`.

        Args:
            cost_report_id: The cost report's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_RECORDED_MONTHS,
                {"page": page, "limit": limit},
                (cost_report_id,),
                timeout,
            ),
        )

    def preview(
        self,
        *,
        include_estimates: bool | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | None | Unset = UNSET,
        settings: CostReportSettingsRequest | Mapping[str, Any] | None | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Preview cost report data.

        Returns the data a cost report with this definition would read, without saving it, to check a
        definition or to read figures no saved report has: the same answer as Get cost report data on the
        report Create cost report saves from the same fields. It takes every field of Create cost report but
        `name` and `folderId`, which only a saved report has. A definition create refuses is refused the same
        way, but for one it reads: a `waterfall` without a comparison, which is read as if no chart type were
        named. Calculations differ twice: a token without `viewCostReports` is refused a definition that names
        one, which create saves and the saved report's data leaves out, and one with an input this token may
        not read answers its `errorMessage` in place of a figure, where create refuses it. With
        `includeEstimates=true`, each series group and breakdown row also carries `estimatedCost`, its
        unbilled-day estimates: each source billed by the month carries its last billed month's cost per day
        onto each later day up to yesterday until the next bill replaces them, and the summary carries their
        sum as `totalEstimatedCost`. They are read apart: `cost`, `percent`, `totalCost` and every comparison
        figure stay billed, a slice of estimates alone reads `cost` 0, and a slice with nothing estimated
        reads `estimatedCost` 0. With it, the combinations rank by billed and estimated cost together and the
        forecast counts the estimates as cost so far, so both can differ from the read without it. Omitted or
        false, the read is billed alone whatever `settings.showEstimates` says, and the response leaves both
        fields out. With it, `estimatedCost` is left out too when no source in the window has a day to
        estimate, as under `measure` `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or
        when, with the workspace's conversion off, an estimate is in a currency other than `totalCost`'s.
        Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
        definition that charts a business metric, names a calculation or is read through a saved filter, and
        `viewBudgets` too for a definition that charts a budget.

        It sends `POST /v1/cost-reports/preview`.

        Args:
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as each series group's and breakdown
                row's `estimatedCost` and the summary's `totalEstimatedCost`, and every other figure stays
                billed. With it, the combinations rank by billed and estimated cost together, so a slice of
                estimates alone can take a top series or row and fold a billed one into `isOther`, and the
                forecast counts the estimates as cost so far. The report's `settings.showEstimates`, which the
                console follows, does not decide it. These are not the cost-of-change estimates of
                `/v1/cost-estimates`. Omitted or false, the read is billed alone and the response carries
                neither field.
            workspace_id: The workspace to read. Left out, it is the client's `workspace_id`.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            group_by: The dimensions the cost is split by, in order. Left out, it is split by `serviceName`,
                and an empty list reads one total. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. Left out, it is the workspace's default window.
            start_date: The first day of a custom window. Required with `custom`, refused with a named window.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named window. Not before `start_date`, and at most 2100-12-31.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. Without a
                comparison, `waterfall` is read as if no chart type were named. Left out, it is `stackedBar`.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`). It
                changes no figure, and one the chart cannot draw is refused as Create cost report refuses it.
                Left out, it is `date`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. It changes no figure. Left out, it is `amount`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with. It has no forecast,
                so a forecast that is only the workspace's default is turned off. Left out, it is the
                workspace's default, or `day` where a count, a unit cost or a drawn calculation rules out a
                running total, and where the window rules out `hour`. A formula, a shifted series or a budget
                series needs a bin other than `cumulative`.
            settings: What the report counts and shows beside its window and groups. A setting left out takes
                the workspace's default.
            saved_filter_id: The saved filter the report is read through, on top of its own filter. The token
                also needs `viewCostReports` on the workspace.
            calculations: The workspace's calculations to read over the report's own cost, in order. Each is
                listed once. At most one is drawn on the chart, and none beside a unit cost, a formula or a
                series on the right axis, or in a `cumulative` bin. The right axis takes every series but a
                budget or a `cost` series that measures `cost`, both beside a report that measures `cost`. One
                that reads something this token may not read answers its `errorMessage` and no figure. At most
                5.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PREVIEW,
            query={"includeEstimates": include_estimates},
            json=PreviewCostReportRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def set_access(
        self,
        cost_report_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set cost report access.

        Restricts the cost report to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the cost
        report. A dashboard's share link leaves a restricted report out, so lifting the restriction of one on
        a dashboard with a live link reads cost. Needs a token with `updateCostReport` on the workspace. It
        also needs `viewCosts` to change what a live share link shows.

        It sends `PUT /v1/cost-reports/{costReportId}/access`.

        Args:
            cost_report_id: The cost report's ID.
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
            ids=(cost_report_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        cost_report_id: str,
        *,
        name: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        settings: UpdateCostReportSettingsRequest | Mapping[str, Any] | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Update cost report.

        Changes the fields the body names. A field left out keeps its value, one left out of settings
        included, and null empties the fields that can be empty. groupBy, calculations, settings.comparison
        and the lists inside settings are replaced whole. An empty list empties groupBy, calculations and
        settings.series, for which null is refused. The workspace's default report, All costs, keeps its name,
        filter and folder: a new name, filter, folder or saved filter for it is refused with 422, while its
        range, grouping, chart and settings save. A share link shows the report as it is saved, so changing
        what a live one shows reads cost. Needs a token with `updateCostReport` on the workspace. It also
        needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            name: The cost report's name. Left out, it stays as it is. From 1 to 200 characters.
            folder_id: The folder to keep the cost report in. Null takes it out of its folder. Left out, it
                stays as it is.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Null removes it. Left out, it stays as it is.
            group_by: The dimensions the cost is split by, in order. An empty list shows one total. Left out,
                they stay as they are. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. A named range removes those days. Left out, it stays as it is.
            start_date: The first day of a custom window. A day is refused while the window is a named range,
                and null while it is `custom`. Left out, it stays as it is.
            end_date: The last day of a custom window, itself included. A day is refused while the window is a
                named range, and null while it is `custom`. Not before `start_date`, and at most 2100-12-31.
                Left out, it stays as it is.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. `waterfall` needs a
                comparison. Left out, it stays as it is.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`).
                `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left
                out, it stays as it is, or becomes `date` where the changed report cannot draw `group`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. A chart that cannot draw shares draws amounts. Left out, it stays as it is.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with, and it turns off a
                forecast the request does not name. Left out, it stays as it is, or `cumulative` becomes `day`
                where a count, a unit cost, the group axis or a drawn calculation rules out a running total. A
                formula, a shifted series or a budget series needs a bin other than `cumulative`.
            settings: The settings to change. One left out stays as it is.
            saved_filter_id: The saved filter the report is read through, on top of its own filter and its
                folders'. A later change to the saved filter changes the report too. Null removes it. Left
                out, it stays as it is.
            calculations: The workspace's calculations the report shows over its own cost, in the order of its
                headline figures. Each is listed once. At most one is drawn on the chart, and none beside a
                unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis
                takes every series but a budget or a `cost` series that measures `cost`, both beside a report
                that measures `cost`. An empty list removes them all. Left out, they stay as they are. At most
                5.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(cost_report_id,),
            json=UpdateCostReportRequest(
                name=name,
                folder_id=folder_id,
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCostReportsResource(AsyncResource):
    """The operations of ``client.cost_reports``."""

    async def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | None | Unset = UNSET,
        settings: CostReportSettingsRequest | Mapping[str, Any] | None | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Create cost report.

        Creates a new cost report configuration. Needs a token with `createCostReport` on the workspace.

        It sends `POST /v1/cost-reports`.

        Args:
            name: The cost report's name. At most 200 characters.
            workspace_id: The workspace to create the cost report in. Left out, it is the client's
                `workspace_id`.
            folder_id: The folder to keep the cost report in. Left out, it is in no folder.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            group_by: The dimensions the cost is split by, in order. Left out, it is split by `serviceName`,
                and an empty list shows one total. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. Left out, it is the workspace's default window.
            start_date: The first day of a custom window. Required with `custom`, refused with a named window.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named window. Not before `start_date`, and at most 2100-12-31.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. `waterfall` needs a
                comparison. Left out, it is `stackedBar`.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`).
                `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left
                out, it is `date`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. A chart that cannot draw shares draws amounts. Left out, it is `amount`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with. It has no forecast,
                so a forecast that is only the workspace's default is turned off. Left out, it is the
                workspace's default, or `day` where a count, a unit cost, the group axis or a drawn
                calculation rules out a running total, and where the window rules out `hour`. A formula, a
                shifted series or a budget series needs a bin other than `cumulative`.
            settings: What the report counts and shows beside its window and groups. A setting left out takes
                the workspace's default.
            saved_filter_id: The saved filter the report is read through, on top of its own filter and its
                folders'. A later change to the saved filter changes the report too.
            calculations: The workspace's calculations the report shows over its own cost, in the order of its
                headline figures. Each is listed once. At most one is drawn on the chart, and none beside a
                unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis
                takes every series but a budget or a `cost` series that measures `cost`, both beside a report
                that measures `cost`. At most 5.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateCostReportRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                folder_id=folder_id,
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        cost_report_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost report.

        Deletes a cost report, removes the dashboard widgets that show it and turns off its report schedules.
        Refused with 409 in_use, naming the budgets, while a budget measures it, and with 422 for the
        workspace's default report. Needs a token with `deleteCostReport` on the workspace.

        It sends `DELETE /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(cost_report_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        cost_report_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Get cost report.

        Returns a specific cost report configuration. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(cost_report_id,), timeout=timeout, response_info=response_info
        )

    async def get_access(
        self,
        cost_report_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get cost report access.

        Returns whether the cost report is restricted and who its grants name. A restricted cost report is
        reached only by the members, teams or organization a grant names, at Can view, Can edit or Can manage,
        and by the organization's Owners and service tokens; workspace access still bounds every grant. Needs
        Can manage on the cost report. Needs a token with `updateCostReport` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/access`.

        Args:
            cost_report_id: The cost report's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_ACCESS,
            ids=(cost_report_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_calculation_data(
        self,
        cost_report_id: str,
        calculation_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CalculationData:
        """Get calculation data.

        Returns one calculation over a cost report's own rows, in the report's window and bin, whether or not
        the report shows it: each input sums the rows the report reads narrowed by its filter. When this token
        may not read an input, `error_message` says so and there is no figure. The read itself does not fail.
        Needs a token with `viewCosts` and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/calculations/{calculationId}/data`.

        Args:
            cost_report_id: The cost report's ID.
            calculation_id: The calculation's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_CALCULATION_DATA,
            ids=(
                cost_report_id,
                calculation_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_data(
        self,
        cost_report_id: str,
        *,
        include_estimates: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Get cost report data.

        Returns the computed cost data for a saved report, with the calculations it reads: the read for a
        report's figures as they are now. A breakdown row's `percent` is its share of the window's total cost;
        with conversion off over several currencies, of the total in its own currency. With
        `includeEstimates=true`, each series group and breakdown row also carries `estimatedCost`, its
        unbilled-day estimates: each source billed by the month carries its last billed month's cost per day
        onto each later day up to yesterday until the next bill replaces them, and the summary carries their
        sum as `totalEstimatedCost`. They are read apart: `cost`, `percent`, `totalCost` and every comparison
        figure stay billed, a slice of estimates alone reads `cost` 0, and a slice with nothing estimated
        reads `estimatedCost` 0. With it, the combinations rank by billed and estimated cost together and the
        forecast counts the estimates as cost so far, so both can differ from the read without it. Omitted or
        false, the read is billed alone whatever `settings.showEstimates` says, and the response leaves both
        fields out. With it, `estimatedCost` is left out too when no source in the window has a day to
        estimate, as under `measure` `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or
        when, with the workspace's conversion off, an estimate is in a currency other than `totalCost`'s.
        Needs a token with `viewCosts` on the workspace for every report, `viewCostReports` too for a report
        that charts a business metric, and to read its calculations, which are left out without it, and
        `viewBudgets` too for a report that charts a budget.

        It sends `GET /v1/cost-reports/{costReportId}/data`.

        Args:
            cost_report_id: The cost report's ID.
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as each series group's and breakdown
                row's `estimatedCost` and the summary's `totalEstimatedCost`, and every other figure stays
                billed. With it, the combinations rank by billed and estimated cost together, so a slice of
                estimates alone can take a top series or row and fold a billed one into `isOther`, and the
                forecast counts the estimates as cost so far. The report's `settings.showEstimates`, which the
                console follows, does not decide it. These are not the cost-of-change estimates of
                `/v1/cost-estimates`. Omitted or false, the read is billed alone and the response carries
                neither field.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_DATA,
            ids=(cost_report_id,),
            query={"includeEstimates": include_estimates},
            timeout=timeout,
            response_info=response_info,
        )

    async def get_recorded_month(
        self,
        cost_report_id: str,
        month: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportRecordedMonth:
        """Get a cost report's recorded month.

        Returns one month (YYYY-MM) the saved report recorded: what it measured, its total, currency,
        conversion notes and breakdown as the report read it on the record day, the cost the total leaves out
        because no exchange rate converted it (unconverted), the connections whose bill Costnative still
        re-reads for the month (connectionsReadAgain, each with the last day it does), and what has changed
        since (laterChanges): connections whose provider restated it after the record, allocation rules,
        segments and virtual tags created, changed or deleted after it, cost adjustments that changed its
        effective cost since (none in a report of billed cost), and whether the report's own definition
        changed. The live total is the report's own read of the month. 404 when the month was not recorded or
        lies before the plan's history. Needs a token with `viewCosts` and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/recorded-months/{month}`.

        Args:
            cost_report_id: The cost report's ID.
            month: The calendar month, `YYYY-MM`. Any other form is refused with 400.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_RECORDED_MONTH,
            ids=(
                cost_report_id,
                month,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_sql(
        self,
        cost_report_id: str,
        *,
        dialect: SqlDialect | str,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportSql:
        """Get cost report SQL.

        Returns the SQL behind a report, to rebuild its figures in your own warehouse, over the bucket
        export's FOCUS columns in one warehouse's syntax, reading `FROM focus_costs`, the table to replace
        with your own, for the window the report's data read resolves today. Amounts are summed per billing
        currency, and a virtual tag is read from the export's `x_VirtualTags` column. A report using a setting
        the export cannot express, such as a segment, or charting further series or a formula, gets no SQL and
        names each such setting in `unsupported`. The SQL is the report's own cost: its comparison, forecast,
        change points and calculations are not part of it. Needs a token with `viewCosts` on the workspace for
        every report, and `viewCostReports` too for a report that charts a business metric.

        It sends `GET /v1/cost-reports/{costReportId}/sql`.

        Args:
            cost_report_id: The cost report's ID.
            dialect: The warehouse whose syntax the SQL is written in.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_SQL,
            ids=(cost_report_id,),
            query={"dialect": dialect},
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostReport, CostReportPage]:
        """List cost reports.

        Returns a workspace's cost reports, or those of one folder. The workspace's default report comes
        first, then the newest. A restricted report this token may not open is left out. Needs a token with
        `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports`.

        Args:
            workspace_id: The workspace whose cost reports are listed. Left out, it is the client's
                `workspace_id`.
            folder_id: Lists only the cost reports filed directly in this folder.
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
                    "folderId": folder_id,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_recorded_months(
        self,
        cost_report_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostReportRecordedMonthSummary, CostReportRecordedMonthSummaryPage]:
        """List a cost report's recorded months.

        Returns the months the saved report recorded, to compare a closed month with what it reads now, newest
        first, within the plan's history: on its workspace's record day (`recordDay`, the 16th unless an Owner
        sets another) each saved report keeps a copy of the previous month, its total and breakdown as the
        report read it then: `totalCost` where the report measured cost, `totalQuantity` where it measured
        usage or a count. The live figures keep following the providers' corrections; the record never
        changes. It is a copy to read the report against, not a period lock. Needs a token with `viewCosts`
        and `viewCostReports` on the workspace.

        It sends `GET /v1/cost-reports/{costReportId}/recorded-months`.

        Args:
            cost_report_id: The cost report's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_RECORDED_MONTHS,
                {"page": page, "limit": limit},
                (cost_report_id,),
                timeout,
            ),
        )

    async def preview(
        self,
        *,
        include_estimates: bool | Unset = UNSET,
        workspace_id: str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | None | Unset = UNSET,
        settings: CostReportSettingsRequest | Mapping[str, Any] | None | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Preview cost report data.

        Returns the data a cost report with this definition would read, without saving it, to check a
        definition or to read figures no saved report has: the same answer as Get cost report data on the
        report Create cost report saves from the same fields. It takes every field of Create cost report but
        `name` and `folderId`, which only a saved report has. A definition create refuses is refused the same
        way, but for one it reads: a `waterfall` without a comparison, which is read as if no chart type were
        named. Calculations differ twice: a token without `viewCostReports` is refused a definition that names
        one, which create saves and the saved report's data leaves out, and one with an input this token may
        not read answers its `errorMessage` in place of a figure, where create refuses it. With
        `includeEstimates=true`, each series group and breakdown row also carries `estimatedCost`, its
        unbilled-day estimates: each source billed by the month carries its last billed month's cost per day
        onto each later day up to yesterday until the next bill replaces them, and the summary carries their
        sum as `totalEstimatedCost`. They are read apart: `cost`, `percent`, `totalCost` and every comparison
        figure stay billed, a slice of estimates alone reads `cost` 0, and a slice with nothing estimated
        reads `estimatedCost` 0. With it, the combinations rank by billed and estimated cost together and the
        forecast counts the estimates as cost so far, so both can differ from the read without it. Omitted or
        false, the read is billed alone whatever `settings.showEstimates` says, and the response leaves both
        fields out. With it, `estimatedCost` is left out too when no source in the window has a day to
        estimate, as under `measure` `usage` or `count`, and `totalEstimatedCost` when `totalCost` is null or
        when, with the workspace's conversion off, an estimate is in a currency other than `totalCost`'s.
        Needs a token with `viewCosts` on the workspace for every definition, `viewCostReports` too for a
        definition that charts a business metric, names a calculation or is read through a saved filter, and
        `viewBudgets` too for a definition that charts a budget.

        It sends `POST /v1/cost-reports/preview`.

        Args:
            include_estimates: Adds the unbilled-day estimates of each source billed by the month beside the
                billed cost: its last billed month's cost per day, carried onto each later day up to yesterday
                until the next bill replaces them. They are read apart, as each series group's and breakdown
                row's `estimatedCost` and the summary's `totalEstimatedCost`, and every other figure stays
                billed. With it, the combinations rank by billed and estimated cost together, so a slice of
                estimates alone can take a top series or row and fold a billed one into `isOther`, and the
                forecast counts the estimates as cost so far. The report's `settings.showEstimates`, which the
                console follows, does not decide it. These are not the cost-of-change estimates of
                `/v1/cost-estimates`. Omitted or false, the read is billed alone and the response carries
                neither field.
            workspace_id: The workspace to read. Left out, it is the client's `workspace_id`.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            group_by: The dimensions the cost is split by, in order. Left out, it is split by `serviceName`,
                and an empty list reads one total. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. Left out, it is the workspace's default window.
            start_date: The first day of a custom window. Required with `custom`, refused with a named window.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named window. Not before `start_date`, and at most 2100-12-31.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. Without a
                comparison, `waterfall` is read as if no chart type were named. Left out, it is `stackedBar`.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`). It
                changes no figure, and one the chart cannot draw is refused as Create cost report refuses it.
                Left out, it is `date`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. It changes no figure. Left out, it is `amount`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with. It has no forecast,
                so a forecast that is only the workspace's default is turned off. Left out, it is the
                workspace's default, or `day` where a count, a unit cost or a drawn calculation rules out a
                running total, and where the window rules out `hour`. A formula, a shifted series or a budget
                series needs a bin other than `cumulative`.
            settings: What the report counts and shows beside its window and groups. A setting left out takes
                the workspace's default.
            saved_filter_id: The saved filter the report is read through, on top of its own filter. The token
                also needs `viewCostReports` on the workspace.
            calculations: The workspace's calculations to read over the report's own cost, in order. Each is
                listed once. At most one is drawn on the chart, and none beside a unit cost, a formula or a
                series on the right axis, or in a `cumulative` bin. The right axis takes every series but a
                budget or a `cost` series that measures `cost`, both beside a report that measures `cost`. One
                that reads something this token may not read answers its `errorMessage` and no figure. At most
                5.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PREVIEW,
            query={"includeEstimates": include_estimates},
            json=PreviewCostReportRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_access(
        self,
        cost_report_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set cost report access.

        Restricts the cost report to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the cost
        report. A dashboard's share link leaves a restricted report out, so lifting the restriction of one on
        a dashboard with a live link reads cost. Needs a token with `updateCostReport` on the workspace. It
        also needs `viewCosts` to change what a live share link shows.

        It sends `PUT /v1/cost-reports/{costReportId}/access`.

        Args:
            cost_report_id: The cost report's ID.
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
            ids=(cost_report_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        cost_report_id: str,
        *,
        name: str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        chart_type: ChartType | str | Unset = UNSET,
        chart_axis: ChartAxis | str | Unset = UNSET,
        chart_values: ChartValues | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        settings: UpdateCostReportSettingsRequest | Mapping[str, Any] | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        calculations: Sequence[CostReportCalculationRequest | Mapping[str, Any]]
        | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReport:
        """Update cost report.

        Changes the fields the body names. A field left out keeps its value, one left out of settings
        included, and null empties the fields that can be empty. groupBy, calculations, settings.comparison
        and the lists inside settings are replaced whole. An empty list empties groupBy, calculations and
        settings.series, for which null is refused. The workspace's default report, All costs, keeps its name,
        filter and folder: a new name, filter, folder or saved filter for it is refused with 422, while its
        range, grouping, chart and settings save. A share link shows the report as it is saved, so changing
        what a live one shows reads cost. Needs a token with `updateCostReport` on the workspace. It also
        needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/cost-reports/{costReportId}`.

        Args:
            cost_report_id: The cost report's ID.
            name: The cost report's name. Left out, it stays as it is. From 1 to 200 characters.
            folder_id: The folder to keep the cost report in. Null takes it out of its folder. Left out, it
                stays as it is.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Null removes it. Left out, it stays as it is.
            group_by: The dimensions the cost is split by, in order. An empty list shows one total. Left out,
                they stay as they are. At most 4.
            date_range: The window as a named range, such as `last30Days`, or `custom` for the days of
                `start_date` and `end_date`. A named range removes those days. Left out, it stays as it is.
            start_date: The first day of a custom window. A day is refused while the window is a named range,
                and null while it is `custom`. Left out, it stays as it is.
            end_date: The last day of a custom window, itself included. A day is refused while the window is a
                named range, and null while it is `custom`. Not before `start_date`, and at most 2100-12-31.
                Left out, it stays as it is.
            chart_type: How the report is drawn, such as `line`, `stackedBar` or `table`. `waterfall` needs a
                comparison. Left out, it stays as it is.
            chart_axis: Whether the chart runs along time (`date`) or draws one bar per group (`group`).
                `group` needs a `bar` or `stackedBar` chart, a grouping and any bin but `cumulative`. Left
                out, it stays as it is, or becomes `date` where the changed report cannot draw `group`.
            chart_values: What the chart draws: `amount`, or `percentOfTotal` for each group's share of its
                bin's total. A chart that cannot draw shares draws amounts. Left out, it stays as it is.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62, and so does the window compared with, and it turns off a
                forecast the request does not name. Left out, it stays as it is, or `cumulative` becomes `day`
                where a count, a unit cost, the group axis or a drawn calculation rules out a running total. A
                formula, a shifted series or a budget series needs a bin other than `cumulative`.
            settings: The settings to change. One left out stays as it is.
            saved_filter_id: The saved filter the report is read through, on top of its own filter and its
                folders'. A later change to the saved filter changes the report too. Null removes it. Left
                out, it stays as it is.
            calculations: The workspace's calculations the report shows over its own cost, in the order of its
                headline figures. Each is listed once. At most one is drawn on the chart, and none beside a
                unit cost, a formula or a series on the right axis, or in a `cumulative` bin. The right axis
                takes every series but a budget or a `cost` series that measures `cost`, both beside a report
                that measures `cost`. An empty list removes them all. Left out, they stay as they are. At most
                5.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(cost_report_id,),
            json=UpdateCostReportRequest(
                name=name,
                folder_id=folder_id,
                filter_=filter_,
                group_by=as_list(group_by),
                date_range=date_range,
                start_date=start_date,
                end_date=end_date,
                chart_type=chart_type,
                chart_axis=chart_axis,
                chart_values=chart_values,
                granularity=granularity,
                settings=settings,
                saved_filter_id=saved_filter_id,
                calculations=as_list(calculations),
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
