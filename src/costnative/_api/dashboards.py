"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.budget_widget_request import BudgetWidgetRequest
from ..models.comparison_mode import ComparisonMode
from ..models.cost_basis import CostBasis
from ..models.cost_report_data import CostReportData
from ..models.cost_report_widget_request import CostReportWidgetRequest
from ..models.create_dashboard_request import CreateDashboardRequest
from ..models.create_dashboard_widget_request import CreateDashboardWidgetRequest
from ..models.dashboard import Dashboard
from ..models.dashboard_page import DashboardPage
from ..models.dashboard_restored import DashboardRestored
from ..models.dashboard_version import DashboardVersion
from ..models.dashboard_version_page import DashboardVersionPage
from ..models.dashboard_widget import DashboardWidget
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.object_access import ObjectAccess
from ..models.object_grant_entry import ObjectGrantEntry
from ..models.report_grouping_request import ReportGroupingRequest
from ..models.savings_view_widget_request import SavingsViewWidgetRequest
from ..models.set_object_access_request import SetObjectAccessRequest
from ..models.text_widget_request import TextWidgetRequest
from ..models.update_budget_widget_request import UpdateBudgetWidgetRequest
from ..models.update_cost_report_widget_request import UpdateCostReportWidgetRequest
from ..models.update_dashboard_request import UpdateDashboardRequest
from ..models.update_dashboard_widget_request import UpdateDashboardWidgetRequest
from ..models.update_savings_view_widget_request import UpdateSavingsViewWidgetRequest
from ..models.update_text_widget_request import UpdateTextWidgetRequest
from ..models.update_widget_position_request import UpdateWidgetPositionRequest
from ..models.widget_position_request import WidgetPositionRequest
from ..types import UNSET, Unset

_CREATE: Operation[Dashboard] = Operation(
    "dashboards.create",
    "POST",
    "/v1/dashboards",
    {201: Dashboard.from_dict},
    idempotent=True,
    versioned=True,
)
_CREATE_WIDGET: Operation[DashboardWidget] = Operation(
    "dashboards.create_widget",
    "POST",
    "/v1/dashboards/{dashboardId}/widgets",
    {201: DashboardWidget.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "dashboards.delete", "DELETE", "/v1/dashboards/{dashboardId}", {}
)
_DELETE_WIDGET: Operation[None] = Operation(
    "dashboards.delete_widget",
    "DELETE",
    "/v1/dashboards/{dashboardId}/widgets/{widgetId}",
    {},
)
_GET: Operation[Dashboard] = Operation(
    "dashboards.get",
    "GET",
    "/v1/dashboards/{dashboardId}",
    {200: Dashboard.from_dict},
    versioned=True,
)
_GET_ACCESS: Operation[ObjectAccess] = Operation(
    "dashboards.get_access",
    "GET",
    "/v1/dashboards/{dashboardId}/access",
    {200: ObjectAccess.from_dict},
)
_GET_WIDGET: Operation[DashboardWidget] = Operation(
    "dashboards.get_widget",
    "GET",
    "/v1/dashboards/{dashboardId}/widgets/{widgetId}",
    {200: DashboardWidget.from_dict},
    versioned=True,
)
_GET_WIDGET_DATA: Operation[CostReportData] = Operation(
    "dashboards.get_widget_data",
    "GET",
    "/v1/dashboards/{dashboardId}/widgets/{widgetId}/data",
    {200: CostReportData.from_dict},
)
_LIST: Operation[DashboardPage] = Operation(
    "dashboards.list",
    "GET",
    "/v1/dashboards",
    {200: DashboardPage.from_dict},
    largest_page=100,
)
_LIST_VERSIONS: Operation[DashboardVersionPage] = Operation(
    "dashboards.list_versions",
    "GET",
    "/v1/dashboards/{dashboardId}/versions",
    {200: DashboardVersionPage.from_dict},
    largest_page=100,
)
_RESTORE_VERSION: Operation[DashboardRestored] = Operation(
    "dashboards.restore_version",
    "POST",
    "/v1/dashboards/{dashboardId}/versions/{versionId}/restore",
    {200: DashboardRestored.from_dict},
)
_SET_ACCESS: Operation[ObjectAccess] = Operation(
    "dashboards.set_access",
    "PUT",
    "/v1/dashboards/{dashboardId}/access",
    {200: ObjectAccess.from_dict},
)
_UPDATE: Operation[Dashboard] = Operation(
    "dashboards.update",
    "PATCH",
    "/v1/dashboards/{dashboardId}",
    {200: Dashboard.from_dict},
    versioned=True,
)
_UPDATE_WIDGET: Operation[DashboardWidget] = Operation(
    "dashboards.update_widget",
    "PATCH",
    "/v1/dashboards/{dashboardId}/widgets/{widgetId}",
    {200: DashboardWidget.from_dict},
    versioned=True,
)


class DashboardsResource(Resource):
    """The operations of ``client.dashboards``."""

    def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        description: None | str | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Create dashboard.

        Creates a dashboard without widgets. A workspace holds at most 100 dashboards. Needs a token with
        `createDashboard` on the workspace. It also needs `updateDashboard` to attach a saved filter.

        It sends `POST /v1/dashboards`.

        Args:
            name: The dashboard's name. At most 200 characters.
            workspace_id: The workspace to create the dashboard in. Left out, it is the client's
                `workspace_id`.
            date_range: The window every report widget is read over, as a named range such as `last30Days`, or
                `custom` for the days of `start_date` and `end_date`. Left out, it is `last30Days`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62. Left out, it is `day`.
            start_date: The first day of a custom window. Required with `custom`, refused with a named range.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named range.
            description: What the dashboard is for, in the words of whoever keeps it. Spaces around it are
                removed, and a blank one is kept as null. At most 500 characters.
            tags: The dashboard's labels, each at most 40 characters. Spaces around one are removed, and
                labels that differ only in case are kept once, as first spelled. At most 10.
            owner_user_id: The member who looks after the dashboard, one who can view the workspace's
                dashboards. Left out, it is the person who creates it, and none when an API token does.
            comparison_mode: What every report widget compares with: `previousPeriod`, the period before, or
                `samePeriodLastYear`, the same days a year earlier. Left out, each report keeps its own
                comparison. `none` and `custom` are refused.
            group_by: The dimensions a widget with `useDashboardGrouping` is split by, in order. Left out or
                empty, each report keeps its own. At most 4.
            cost_basis: Which cost every report widget counts: `billed`, `effective`, `list` or `contracted`.
                Left out, each report keeps its own.
            filter_: Which cost every report widget counts, as CQL such as `costs.provider = 'aws'` or as the
                cost filter document, on top of its report's own filter. Its conditions are joined with `AND`
                only, and its JSON document has at most 6,000 characters once URL-encoded. Left out, it
                narrows nothing.
            folder_id: The folder to keep the dashboard in. Left out, it is in no folder.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters
                and `filter_`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateDashboardRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                date_range=date_range,
                granularity=granularity,
                start_date=start_date,
                end_date=end_date,
                description=description,
                tags=tags,
                owner_user_id=owner_user_id,
                comparison_mode=comparison_mode,
                group_by=as_list(group_by),
                cost_basis=cost_basis,
                filter_=filter_,
                folder_id=folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def create_widget(
        self,
        dashboard_id: str,
        *,
        title: str,
        position: WidgetPositionRequest | Mapping[str, Any],
        cost_report: CostReportWidgetRequest | Mapping[str, Any] | None | Unset = UNSET,
        budget: BudgetWidgetRequest | Mapping[str, Any] | None | Unset = UNSET,
        savings_view: None
        | SavingsViewWidgetRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        text: None | TextWidgetRequest | Mapping[str, Any] | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Create dashboard widget.

        Adds a widget to a dashboard: a saved cost report drawn as a chart, a table, a KPI or its changes, a
        budget's spend against its amount, a saved savings view drawn as a table or a KPI, or words, rendered
        as markdown emphasis without HTML. The body names exactly one of `costReport`, `budget`, `savingsView`
        and `text`, which is the type of the widget for good. At most 50 per dashboard. A share link shows the
        dashboard as it is saved, so adding a report to one a live link shows reads cost. Needs a token with
        `viewCostReports` on the workspace for every widget, `updateDashboard` to change the dashboard,
        `viewBudgets` too for a budget widget, and `viewSavingsFindings` too for a savings view widget. It
        also needs `viewCosts` to change what a live share link shows.

        It sends `POST /v1/dashboards/{dashboardId}/widgets`.

        Args:
            dashboard_id: The dashboard's ID.
            title: The widget's title. At most 200 characters.
            position: Where the widget sits on the dashboard's grid.
            cost_report: A saved cost report to show. A widget names exactly one of this, `budget`,
                `savings_view` and `text`.
            budget: A budget to show. A widget names exactly one of this, `cost_report`, `savings_view` and
                `text`.
            savings_view: A savings view to show. A widget names exactly one of this, `cost_report`, `budget`
                and `text`.
            text: Words to show. A widget names exactly one of this, `cost_report`, `budget` and
                `savings_view`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE_WIDGET,
            ids=(dashboard_id,),
            json=CreateDashboardWidgetRequest(
                title=title,
                position=position,
                cost_report=cost_report,
                budget=budget,
                savings_view=savings_view,
                text=text,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        dashboard_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete dashboard.

        Deletes a dashboard and all its widgets. Needs a token with `deleteDashboard` on the workspace.

        It sends `DELETE /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(dashboard_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def delete_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete dashboard widget.

        Removes one widget from a dashboard; the report it rendered is untouched. A delete that another
        request's change or delete of the widget overtook answers 409 concurrency_conflict and removes
        nothing. Needs a token with `updateDashboard` on the workspace.

        It sends `DELETE /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        dashboard_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Get dashboard.

        Returns a specific dashboard with widgets. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(dashboard_id,), timeout=timeout, response_info=response_info
        )

    def get_access(
        self,
        dashboard_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get dashboard access.

        Returns whether the dashboard is restricted and who its grants name. A restricted dashboard is reached
        only by the members, teams or organization a grant names, at Can view, Can edit or Can manage, and by
        the organization's Owners and service tokens; workspace access still bounds every grant. Needs Can
        manage on the dashboard. Needs a token with `updateDashboard` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/access`.

        Args:
            dashboard_id: The dashboard's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_ACCESS,
            ids=(dashboard_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Get dashboard widget.

        Returns one widget of a dashboard. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def get_widget_data(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Get dashboard widget data.

        Returns a report widget's computed cost data as its dashboard shows it: the widget's report read
        through the dashboard's saved filter and over the dashboard's date range, unless the widget sets its
        own. A widget of another type has no cost data and is refused, and one whose cost report was deleted
        answers 404. A chart carries the calculation its report draws, in `calculations`, and a KPI showing a
        calculation carries it in `kpi_calculation`. A KPI showing the month-end forecast reads the current
        month and carries it in `forecast.total`; `forecast` is null on the month's last day or with too
        little history. A widget drawn as its changes carries the tree in `changes`, or the reason it has none
        in `changes_unavailable_reason`. A dashboard or widget read by the hour leaves out a comparison whose
        hours are no longer kept. Needs a token with `viewDashboards` on the workspace to read the dashboard,
        `viewCosts` to read the widget's cost, `viewCostReports` too for a widget whose report charts a
        business metric, and to read its calculations, which are left out without it, and `viewBudgets` too
        for a widget whose report charts a budget.

        It sends `GET /v1/dashboards/{dashboardId}/widgets/{widgetId}/data`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_WIDGET_DATA,
            ids=(
                dashboard_id,
                widget_id,
            ),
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
    ) -> Pages[Dashboard, DashboardPage]:
        """List dashboards.

        Returns all dashboards for a workspace, oldest first, optionally filtered by folder. Needs a token
        with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards`.

        Args:
            workspace_id: The workspace whose dashboards are listed. Left out, it is the client's
                `workspace_id`.
            folder_id: Lists only the dashboards filed directly in this folder.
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

    def list_versions(
        self,
        dashboard_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[DashboardVersion, DashboardVersionPage]:
        """List dashboard versions.

        Returns the dashboard's saved states, newest first. Every change to the dashboard or its widgets
        records one; one author's changes within ten minutes of the version's first are one version, and a
        dashboard keeps its newest 50. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/versions`.

        Args:
            dashboard_id: The dashboard's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_VERSIONS, {"page": page, "limit": limit}, (dashboard_id,), timeout
            ),
        )

    def restore_version(
        self,
        dashboard_id: str,
        version_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardRestored:
        """Restore dashboard version.

        Puts the dashboard back as the version holds it: its name, date range, saved filter, filter,
        comparison, grouping, cost basis and widgets. Its description, tags, owner and folder stay as they
        are. A saved filter deleted since is left out, and savedFilterId is then null. A version whose filter
        or grouping names a virtual tag or segment deleted since is not restored, and the 404 names what is
        gone. A widget still on the dashboard keeps its id; one removed since is added again with a new id;
        one added since is removed. A widget whose report, budget or savings view was deleted is left out and
        listed in skippedWidgets, one of a savings view without its title for a token without
        viewSavingsFindings. The restore is recorded as the newest version. A share link shows the dashboard
        as it is saved, so a restore that changes what a live one shows reads cost. Needs a token with
        `updateDashboard` on the workspace for every request, `viewSavingsFindings` too when the restore adds
        a savings view widget back, and `viewBudgets` too when it draws a budget as a table again. It also
        needs `viewCosts` to change what a live share link shows.

        It sends `POST /v1/dashboards/{dashboardId}/versions/{versionId}/restore`.

        Args:
            dashboard_id: The dashboard's ID.
            version_id: The version's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _RESTORE_VERSION,
            ids=(
                dashboard_id,
                version_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def set_access(
        self,
        dashboard_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set dashboard access.

        Restricts the dashboard to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the
        dashboard. Needs a token with `updateDashboard` on the workspace.

        It sends `PUT /v1/dashboards/{dashboardId}/access`.

        Args:
            dashboard_id: The dashboard's ID.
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
            ids=(dashboard_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        dashboard_id: str,
        *,
        name: str | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        description: None | str | Unset = UNSET,
        tags: builtins.list[str] | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Update dashboard.

        Changes the fields the body names. A field left out keeps its value, and null empties a field that can
        be empty. A share link shows the dashboard as it is saved, so changing the range, filter, saved
        filter, comparison, grouping or cost basis a live one shows reads cost. Needs a token with
        `updateDashboard` on the workspace. It also needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            name: The dashboard's name. Left out, it stays as it is. At most 200 characters.
            date_range: The window every report widget is read over, as a named range such as `last30Days`, or
                `custom` for the days of `start_date` and `end_date`. A named range removes those days. Left
                out, it stays as it is.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62. Left out, it stays as it is.
            start_date: The first day of a custom window. A day is refused while the window is a named range,
                and null while it is `custom`. Left out, it stays as it is.
            end_date: The last day of a custom window, itself included. A day is refused while the window is a
                named range, and null while it is `custom`. Left out, it stays as it is.
            description: What the dashboard is for, in the words of whoever keeps it. Spaces around it are
                removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
            tags: The dashboard's labels, each at most 40 characters, in place of the ones it has. Spaces
                around one are removed, and labels that differ only in case are kept once, as first spelled.
                An empty list removes them all. Left out, they stay as they are. At most 10.
            owner_user_id: The member who looks after the dashboard, one who can view the workspace's
                dashboards. Null removes the owner. Left out, it stays as it is.
            comparison_mode: What every report widget compares with: `previousPeriod`, the period before, or
                `samePeriodLastYear`, the same days a year earlier. Null returns each report to its own
                comparison. Left out, it stays as it is. `none` and `custom` are refused.
            group_by: The dimensions a widget with `useDashboardGrouping` is split by, in order. An empty list
                returns each report to its own. Left out, they stay as they are. At most 4.
            cost_basis: Which cost every report widget counts: `billed`, `effective`, `list` or `contracted`.
                Null returns each report to its own. Left out, it stays as it is.
            filter_: Which cost every report widget counts, as CQL such as `costs.provider = 'aws'` or as the
                cost filter document, on top of its report's own filter. Its conditions are joined with `AND`
                only, and its JSON document has at most 6,000 characters once URL-encoded. Null removes it.
                Left out, it stays as it is.
            folder_id: The folder to keep the dashboard in. Null takes it out of its folder. Left out, it
                stays as it is.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters
                and `filter_`. Null removes it. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(dashboard_id,),
            json=UpdateDashboardRequest(
                name=name,
                date_range=date_range,
                granularity=granularity,
                start_date=start_date,
                end_date=end_date,
                description=description,
                tags=tags,
                owner_user_id=owner_user_id,
                comparison_mode=comparison_mode,
                group_by=as_list(group_by),
                cost_basis=cost_basis,
                filter_=filter_,
                folder_id=folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def update_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        title: None | str | Unset = UNSET,
        position: UpdateWidgetPositionRequest | Mapping[str, Any] | Unset = UNSET,
        cost_report: None
        | Unset
        | UpdateCostReportWidgetRequest
        | Mapping[str, Any] = UNSET,
        budget: None | Unset | UpdateBudgetWidgetRequest | Mapping[str, Any] = UNSET,
        savings_view: None
        | Unset
        | UpdateSavingsViewWidgetRequest
        | Mapping[str, Any] = UNSET,
        text: None | Unset | UpdateTextWidgetRequest | Mapping[str, Any] = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Update dashboard widget.

        Changes the fields the body names. A field left out keeps its value, down to one side of the position
        and one field of an option, null removes a field of an option or the option, and null options remove
        them all. Null is taken in the title only where the widget answers null, and changes nothing. Fields
        that need each other, such as a custom range and its two days, are checked as the change leaves them.
        The body names what to change under the widget's own type; the type and what the widget shows stay, so
        a different report is a new widget. A change that another request's change or delete of the widget
        overtook answers 409 concurrency_conflict and changes nothing. A share link shows the dashboard as it
        is saved, so changing what a live one reads for a report widget reads cost. Needs a token with
        `updateDashboard` on the workspace to change the dashboard, and `viewBudgets` too to turn a budget
        widget into a table. It also needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            title: The widget's title. Left out, it stays as it is. Null is taken only for a widget that
                answers null, and changes nothing. At most 200 characters.
            position: Where the widget sits on the dashboard's grid. A part left out stays as it is.
            cost_report: What to change of a `cost_report` widget. Every other takes none. Left out or null,
                it stays as it is.
            budget: What to change of a `budget` widget. Every other takes none. Left out or null, it stays as
                it is.
            savings_view: What to change of a `savings_view` widget. Every other takes none. Left out or null,
                it stays as it is.
            text: What to change of a `text` widget. Every other takes none. Left out or null, it stays as it
                is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            json=UpdateDashboardWidgetRequest(
                title=title,
                position=position,
                cost_report=cost_report,
                budget=budget,
                savings_view=savings_view,
                text=text,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncDashboardsResource(AsyncResource):
    """The operations of ``client.dashboards``."""

    async def create(
        self,
        *,
        name: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        description: None | str | Unset = UNSET,
        tags: builtins.list[str] | None | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Create dashboard.

        Creates a dashboard without widgets. A workspace holds at most 100 dashboards. Needs a token with
        `createDashboard` on the workspace. It also needs `updateDashboard` to attach a saved filter.

        It sends `POST /v1/dashboards`.

        Args:
            name: The dashboard's name. At most 200 characters.
            workspace_id: The workspace to create the dashboard in. Left out, it is the client's
                `workspace_id`.
            date_range: The window every report widget is read over, as a named range such as `last30Days`, or
                `custom` for the days of `start_date` and `end_date`. Left out, it is `last30Days`.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62. Left out, it is `day`.
            start_date: The first day of a custom window. Required with `custom`, refused with a named range.
            end_date: The last day of a custom window, itself included. Required with `custom`, refused with a
                named range.
            description: What the dashboard is for, in the words of whoever keeps it. Spaces around it are
                removed, and a blank one is kept as null. At most 500 characters.
            tags: The dashboard's labels, each at most 40 characters. Spaces around one are removed, and
                labels that differ only in case are kept once, as first spelled. At most 10.
            owner_user_id: The member who looks after the dashboard, one who can view the workspace's
                dashboards. Left out, it is the person who creates it, and none when an API token does.
            comparison_mode: What every report widget compares with: `previousPeriod`, the period before, or
                `samePeriodLastYear`, the same days a year earlier. Left out, each report keeps its own
                comparison. `none` and `custom` are refused.
            group_by: The dimensions a widget with `useDashboardGrouping` is split by, in order. Left out or
                empty, each report keeps its own. At most 4.
            cost_basis: Which cost every report widget counts: `billed`, `effective`, `list` or `contracted`.
                Left out, each report keeps its own.
            filter_: Which cost every report widget counts, as CQL such as `costs.provider = 'aws'` or as the
                cost filter document, on top of its report's own filter. Its conditions are joined with `AND`
                only, and its JSON document has at most 6,000 characters once URL-encoded. Left out, it
                narrows nothing.
            folder_id: The folder to keep the dashboard in. Left out, it is in no folder.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters
                and `filter_`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateDashboardRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                date_range=date_range,
                granularity=granularity,
                start_date=start_date,
                end_date=end_date,
                description=description,
                tags=tags,
                owner_user_id=owner_user_id,
                comparison_mode=comparison_mode,
                group_by=as_list(group_by),
                cost_basis=cost_basis,
                filter_=filter_,
                folder_id=folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def create_widget(
        self,
        dashboard_id: str,
        *,
        title: str,
        position: WidgetPositionRequest | Mapping[str, Any],
        cost_report: CostReportWidgetRequest | Mapping[str, Any] | None | Unset = UNSET,
        budget: BudgetWidgetRequest | Mapping[str, Any] | None | Unset = UNSET,
        savings_view: None
        | SavingsViewWidgetRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        text: None | TextWidgetRequest | Mapping[str, Any] | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Create dashboard widget.

        Adds a widget to a dashboard: a saved cost report drawn as a chart, a table, a KPI or its changes, a
        budget's spend against its amount, a saved savings view drawn as a table or a KPI, or words, rendered
        as markdown emphasis without HTML. The body names exactly one of `costReport`, `budget`, `savingsView`
        and `text`, which is the type of the widget for good. At most 50 per dashboard. A share link shows the
        dashboard as it is saved, so adding a report to one a live link shows reads cost. Needs a token with
        `viewCostReports` on the workspace for every widget, `updateDashboard` to change the dashboard,
        `viewBudgets` too for a budget widget, and `viewSavingsFindings` too for a savings view widget. It
        also needs `viewCosts` to change what a live share link shows.

        It sends `POST /v1/dashboards/{dashboardId}/widgets`.

        Args:
            dashboard_id: The dashboard's ID.
            title: The widget's title. At most 200 characters.
            position: Where the widget sits on the dashboard's grid.
            cost_report: A saved cost report to show. A widget names exactly one of this, `budget`,
                `savings_view` and `text`.
            budget: A budget to show. A widget names exactly one of this, `cost_report`, `savings_view` and
                `text`.
            savings_view: A savings view to show. A widget names exactly one of this, `cost_report`, `budget`
                and `text`.
            text: Words to show. A widget names exactly one of this, `cost_report`, `budget` and
                `savings_view`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE_WIDGET,
            ids=(dashboard_id,),
            json=CreateDashboardWidgetRequest(
                title=title,
                position=position,
                cost_report=cost_report,
                budget=budget,
                savings_view=savings_view,
                text=text,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        dashboard_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete dashboard.

        Deletes a dashboard and all its widgets. Needs a token with `deleteDashboard` on the workspace.

        It sends `DELETE /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(dashboard_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete dashboard widget.

        Removes one widget from a dashboard; the report it rendered is untouched. A delete that another
        request's change or delete of the widget overtook answers 409 concurrency_conflict and removes
        nothing. Needs a token with `updateDashboard` on the workspace.

        It sends `DELETE /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        dashboard_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Get dashboard.

        Returns a specific dashboard with widgets. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(dashboard_id,), timeout=timeout, response_info=response_info
        )

    async def get_access(
        self,
        dashboard_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get dashboard access.

        Returns whether the dashboard is restricted and who its grants name. A restricted dashboard is reached
        only by the members, teams or organization a grant names, at Can view, Can edit or Can manage, and by
        the organization's Owners and service tokens; workspace access still bounds every grant. Needs Can
        manage on the dashboard. Needs a token with `updateDashboard` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/access`.

        Args:
            dashboard_id: The dashboard's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_ACCESS,
            ids=(dashboard_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Get dashboard widget.

        Returns one widget of a dashboard. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_widget_data(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostReportData:
        """Get dashboard widget data.

        Returns a report widget's computed cost data as its dashboard shows it: the widget's report read
        through the dashboard's saved filter and over the dashboard's date range, unless the widget sets its
        own. A widget of another type has no cost data and is refused, and one whose cost report was deleted
        answers 404. A chart carries the calculation its report draws, in `calculations`, and a KPI showing a
        calculation carries it in `kpi_calculation`. A KPI showing the month-end forecast reads the current
        month and carries it in `forecast.total`; `forecast` is null on the month's last day or with too
        little history. A widget drawn as its changes carries the tree in `changes`, or the reason it has none
        in `changes_unavailable_reason`. A dashboard or widget read by the hour leaves out a comparison whose
        hours are no longer kept. Needs a token with `viewDashboards` on the workspace to read the dashboard,
        `viewCosts` to read the widget's cost, `viewCostReports` too for a widget whose report charts a
        business metric, and to read its calculations, which are left out without it, and `viewBudgets` too
        for a widget whose report charts a budget.

        It sends `GET /v1/dashboards/{dashboardId}/widgets/{widgetId}/data`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_WIDGET_DATA,
            ids=(
                dashboard_id,
                widget_id,
            ),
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
    ) -> AsyncPages[Dashboard, DashboardPage]:
        """List dashboards.

        Returns all dashboards for a workspace, oldest first, optionally filtered by folder. Needs a token
        with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards`.

        Args:
            workspace_id: The workspace whose dashboards are listed. Left out, it is the client's
                `workspace_id`.
            folder_id: Lists only the dashboards filed directly in this folder.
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

    def list_versions(
        self,
        dashboard_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[DashboardVersion, DashboardVersionPage]:
        """List dashboard versions.

        Returns the dashboard's saved states, newest first. Every change to the dashboard or its widgets
        records one; one author's changes within ten minutes of the version's first are one version, and a
        dashboard keeps its newest 50. Needs a token with `viewDashboards` on the workspace.

        It sends `GET /v1/dashboards/{dashboardId}/versions`.

        Args:
            dashboard_id: The dashboard's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_VERSIONS, {"page": page, "limit": limit}, (dashboard_id,), timeout
            ),
        )

    async def restore_version(
        self,
        dashboard_id: str,
        version_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardRestored:
        """Restore dashboard version.

        Puts the dashboard back as the version holds it: its name, date range, saved filter, filter,
        comparison, grouping, cost basis and widgets. Its description, tags, owner and folder stay as they
        are. A saved filter deleted since is left out, and savedFilterId is then null. A version whose filter
        or grouping names a virtual tag or segment deleted since is not restored, and the 404 names what is
        gone. A widget still on the dashboard keeps its id; one removed since is added again with a new id;
        one added since is removed. A widget whose report, budget or savings view was deleted is left out and
        listed in skippedWidgets, one of a savings view without its title for a token without
        viewSavingsFindings. The restore is recorded as the newest version. A share link shows the dashboard
        as it is saved, so a restore that changes what a live one shows reads cost. Needs a token with
        `updateDashboard` on the workspace for every request, `viewSavingsFindings` too when the restore adds
        a savings view widget back, and `viewBudgets` too when it draws a budget as a table again. It also
        needs `viewCosts` to change what a live share link shows.

        It sends `POST /v1/dashboards/{dashboardId}/versions/{versionId}/restore`.

        Args:
            dashboard_id: The dashboard's ID.
            version_id: The version's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _RESTORE_VERSION,
            ids=(
                dashboard_id,
                version_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_access(
        self,
        dashboard_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set dashboard access.

        Restricts the dashboard to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the
        dashboard. Needs a token with `updateDashboard` on the workspace.

        It sends `PUT /v1/dashboards/{dashboardId}/access`.

        Args:
            dashboard_id: The dashboard's ID.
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
            ids=(dashboard_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        dashboard_id: str,
        *,
        name: str | Unset = UNSET,
        date_range: DateRange | str | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        description: None | str | Unset = UNSET,
        tags: builtins.list[str] | Unset = UNSET,
        owner_user_id: None | str | Unset = UNSET,
        comparison_mode: ComparisonMode | str | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        folder_id: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Dashboard:
        """Update dashboard.

        Changes the fields the body names. A field left out keeps its value, and null empties a field that can
        be empty. A share link shows the dashboard as it is saved, so changing the range, filter, saved
        filter, comparison, grouping or cost basis a live one shows reads cost. Needs a token with
        `updateDashboard` on the workspace. It also needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/dashboards/{dashboardId}`.

        Args:
            dashboard_id: The dashboard's ID.
            name: The dashboard's name. Left out, it stays as it is. At most 200 characters.
            date_range: The window every report widget is read over, as a named range such as `last30Days`, or
                `custom` for the days of `start_date` and `end_date`. A named range removes those days. Left
                out, it stays as it is.
            granularity: How the cost is split over time, such as `day` or `month`. `hour` needs a window of
                at most 31 days within the last 62. Left out, it stays as it is.
            start_date: The first day of a custom window. A day is refused while the window is a named range,
                and null while it is `custom`. Left out, it stays as it is.
            end_date: The last day of a custom window, itself included. A day is refused while the window is a
                named range, and null while it is `custom`. Left out, it stays as it is.
            description: What the dashboard is for, in the words of whoever keeps it. Spaces around it are
                removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
            tags: The dashboard's labels, each at most 40 characters, in place of the ones it has. Spaces
                around one are removed, and labels that differ only in case are kept once, as first spelled.
                An empty list removes them all. Left out, they stay as they are. At most 10.
            owner_user_id: The member who looks after the dashboard, one who can view the workspace's
                dashboards. Null removes the owner. Left out, it stays as it is.
            comparison_mode: What every report widget compares with: `previousPeriod`, the period before, or
                `samePeriodLastYear`, the same days a year earlier. Null returns each report to its own
                comparison. Left out, it stays as it is. `none` and `custom` are refused.
            group_by: The dimensions a widget with `useDashboardGrouping` is split by, in order. An empty list
                returns each report to its own. Left out, they stay as they are. At most 4.
            cost_basis: Which cost every report widget counts: `billed`, `effective`, `list` or `contracted`.
                Null returns each report to its own. Left out, it stays as it is.
            filter_: Which cost every report widget counts, as CQL such as `costs.provider = 'aws'` or as the
                cost filter document, on top of its report's own filter. Its conditions are joined with `AND`
                only, and its JSON document has at most 6,000 characters once URL-encoded. Null removes it.
                Left out, it stays as it is.
            folder_id: The folder to keep the dashboard in. Null takes it out of its folder. Left out, it
                stays as it is.
            saved_filter_id: The saved filter its cost reports are read through, on top of their own filters
                and `filter_`. Null removes it. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(dashboard_id,),
            json=UpdateDashboardRequest(
                name=name,
                date_range=date_range,
                granularity=granularity,
                start_date=start_date,
                end_date=end_date,
                description=description,
                tags=tags,
                owner_user_id=owner_user_id,
                comparison_mode=comparison_mode,
                group_by=as_list(group_by),
                cost_basis=cost_basis,
                filter_=filter_,
                folder_id=folder_id,
                saved_filter_id=saved_filter_id,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def update_widget(
        self,
        dashboard_id: str,
        widget_id: str,
        *,
        title: None | str | Unset = UNSET,
        position: UpdateWidgetPositionRequest | Mapping[str, Any] | Unset = UNSET,
        cost_report: None
        | Unset
        | UpdateCostReportWidgetRequest
        | Mapping[str, Any] = UNSET,
        budget: None | Unset | UpdateBudgetWidgetRequest | Mapping[str, Any] = UNSET,
        savings_view: None
        | Unset
        | UpdateSavingsViewWidgetRequest
        | Mapping[str, Any] = UNSET,
        text: None | Unset | UpdateTextWidgetRequest | Mapping[str, Any] = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> DashboardWidget:
        """Update dashboard widget.

        Changes the fields the body names. A field left out keeps its value, down to one side of the position
        and one field of an option, null removes a field of an option or the option, and null options remove
        them all. Null is taken in the title only where the widget answers null, and changes nothing. Fields
        that need each other, such as a custom range and its two days, are checked as the change leaves them.
        The body names what to change under the widget's own type; the type and what the widget shows stay, so
        a different report is a new widget. A change that another request's change or delete of the widget
        overtook answers 409 concurrency_conflict and changes nothing. A share link shows the dashboard as it
        is saved, so changing what a live one reads for a report widget reads cost. Needs a token with
        `updateDashboard` on the workspace to change the dashboard, and `viewBudgets` too to turn a budget
        widget into a table. It also needs `viewCosts` to change what a live share link shows.

        It sends `PATCH /v1/dashboards/{dashboardId}/widgets/{widgetId}`.

        Args:
            dashboard_id: The dashboard's ID.
            widget_id: The widget's ID.
            title: The widget's title. Left out, it stays as it is. Null is taken only for a widget that
                answers null, and changes nothing. At most 200 characters.
            position: Where the widget sits on the dashboard's grid. A part left out stays as it is.
            cost_report: What to change of a `cost_report` widget. Every other takes none. Left out or null,
                it stays as it is.
            budget: What to change of a `budget` widget. Every other takes none. Left out or null, it stays as
                it is.
            savings_view: What to change of a `savings_view` widget. Every other takes none. Left out or null,
                it stays as it is.
            text: What to change of a `text` widget. Every other takes none. Left out or null, it stays as it
                is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE_WIDGET,
            ids=(
                dashboard_id,
                widget_id,
            ),
            json=UpdateDashboardWidgetRequest(
                title=title,
                position=position,
                cost_report=cost_report,
                budget=budget,
                savings_view=savings_view,
                text=text,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
