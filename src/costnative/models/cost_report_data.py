from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis
from ..models.granularity import Granularity
from ..models.report_changes_unavailable_reason import ReportChangesUnavailableReason
from ..models.shared_cost_display import SharedCostDisplay

if TYPE_CHECKING:
    from ..models.billed_through_connection import BilledThroughConnection
    from ..models.cost_change_tree import CostChangeTree
    from ..models.provider_unstated_cost import ProviderUnstatedCost
    from ..models.report_breakdown_item import ReportBreakdownItem
    from ..models.report_calculation_figure import ReportCalculationFigure
    from ..models.report_change_point import ReportChangePoint
    from ..models.report_comparison import ReportComparison
    from ..models.report_forecast import ReportForecast
    from ..models.report_formula_result import ReportFormulaResult
    from ..models.report_group_forecast import ReportGroupForecast
    from ..models.report_grouping import ReportGrouping
    from ..models.report_month_end_forecast import ReportMonthEndForecast
    from ..models.report_series_figure import ReportSeriesFigure
    from ..models.report_series_point import ReportSeriesPoint
    from ..models.report_summary import ReportSummary
    from ..models.report_unit_cost import ReportUnitCost


T = TypeVar("T", bound="CostReportData")


@_attrs_define
class CostReportData:
    """
    Attributes:
        workspace_id (str): The workspace the report was read in.
        cost_basis (CostBasis | str): Which cost is counted: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
        shared_cost_display (None | SharedCostDisplay | str): How a report grouped by `segment` shows shared cost:
            `split` between the segments, or `shownOnItsOwn` as unallocated cost. Null for a report not grouped by
            `segment`, for another measure than `cost` and for a workspace without a shared segment.
        granularity (Granularity | str): How the figures are split over time, such as `day` or `month`. On a dashboard
            widget it is the dashboard's or the widget's own where one is set, not the report's.
        group_by (list[ReportGrouping]): The dimensions the figures are split by, in the order of each group's `values`.
            Empty for one total.
        summary (ReportSummary): The report's total over the window, its change, its currency and what it measures.
        series (list[ReportSeriesPoint]): What is measured over time: one point for each bin, with its largest groups
            and the remainder.
        breakdown (list[ReportBreakdownItem]): What is measured by group over the whole window, the largest first, with
            the remainder as one item.
        changes (CostChangeTree | None): What rose and fell on a dashboard widget drawn as `changes`, down to the groups
            behind it. Null for a report and for every other widget.
        changes_unavailable_reason (None | ReportChangesUnavailableReason | str): Why a widget drawn as `changes` has
            none: `notCompared` when nothing is compared, `notCost` when the report does not measure cost, or `notInPlan`.
            Null otherwise.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        comparison (None | ReportComparison): The window compared with and its figure beside each bin of the report.
            Null when the report's `settings.comparison.mode` is `none`, when the plan does not let you read either window
            whole, when the two windows are not in one currency or unit, and when the workspace has no connection to read.
        comparison_history_start_date (datetime.date | None): The first day the plan lets you read, when the window
            compared with began before it. `comparison` is then `null`. Null when that window was read whole.
        connections_without_hours (list[str]): The connections with no hourly cost in a window read by the hour. Their
            cost is missing from every hour, not zero. Empty for every other bin.
        providers_without_cost_basis (list[ProviderUnstatedCost]): The providers whose bills state no `list` or
            `contracted` cost, each with the effective cost that every other figure leaves out. Empty when the report counts
            billed or effective cost.
        forecast (None | ReportForecast): The cost expected from the first day still arriving to the end of the window.
            Null when `showForecast` is off, the report does not measure cost, the window ends today or earlier, the window
            holds more than one currency and the workspace converts none, or the history is too short to forecast.
        forecast_groups (list[ReportGroupForecast] | None): The forecast of each group a `line` chart draws, from that
            group's own history, so they need not add up to `forecast`. A group with no cost to forecast from is left out.
            Null when `forecastByGroup` is off, the chart is not a grouped line, or there is no `forecast`.
        month_end_forecast (None | ReportMonthEndForecast): Where the largest groups will end the current month,
            whatever the report's window. Each is forecast on its own, so they need not add up to `forecast`. Null when the
            report has no `forecast` or no grouping, and on a dashboard widget.
        change_points (list[ReportChangePoint] | None): Where the total moved to a new level and stayed there, in date
            order. A move counts when it is at least 10% of the window's average, is more than the usual swings explain and
            lasts at least three bins. Null when `showChangePoints` is off. At most 5.
        formula (None | ReportFormulaResult): The report's formula, worked out for each bin and each group. Null when it
            charts no formula, and when the workspace has no connection to read.
        series_figures (list[ReportSeriesFigure]): Each further series of the report, over the whole report. Empty when
            there are none, and when the workspace has no connection to read.
        calculations (list[ReportCalculationFigure]): The report's calculations over its own cost, window and bins, and
            on a dashboard widget only the one its chart draws. Empty when there are none, and when the token may not read
            cost reports (`viewCostReports`).
        kpi_calculation (None | ReportCalculationFigure): The calculation a KPI widget shows. Null for a report and any
            other widget, when the calculation was deleted, and when the token may not read cost reports
            (`viewCostReports`).
        data_through_date (datetime.date | None): The latest day every connection billed by the day has delivered cost
            for. A later day may still change. Null until one has delivered.
        connections_billed_by_month (list[BilledThroughConnection]): The connections billed by the month, each with the
            last day it is billed through. A later day holds no cost of theirs yet, which is no drop in spend.
        settled_through_date (datetime.date): The last day whose cost has settled. A later day still misses part of its
            cost, so less on it is no drop in spend.
        has_sample_data (bool): Whether some or all of the cost is the made-up sample data a new organization starts
            with.
        unit_cost (None | ReportUnitCost): The business metric's line beside each bin of the report. Null when the
            report has no such metric, it was deleted, or the report's measure or bin has no figure for it.
        resource_names (dict[str, str] | None): The name of each resource in a report grouped by `resourceId`, by
            resource ID. One the bill does not name is left out. Null when no resource has a name, and for any other
            grouping.
        account_names (dict[str, str] | None): The name of each account in a report grouped by `subAccount` or
            `billingAccount`, by account ID. Null when no account has a name, and for any other grouping.
        cluster_names (dict[str, str] | None): The name of each cluster in a report grouped by `cluster`, by cluster ID.
            Null when no cluster has a name, and for any other grouping.
        connection_names (dict[str, str] | None): The name of each connection in a report grouped by `connection`, by
            its key in `series` and `breakdown`. Null when none has a name, and for any other grouping.
        commitment_names (dict[str, str] | None): The name of each commitment in a report grouped by `commitmentId`, by
            its ID in `series` and `breakdown`: the latest name the bill gives it, else its provider's description. Null
            when none has a name, and for any other grouping.
    """

    workspace_id: str
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    shared_cost_display: None | SharedCostDisplay | str
    granularity: Granularity | str
    group_by: list[ReportGrouping]
    summary: ReportSummary
    series: list[ReportSeriesPoint]
    breakdown: list[ReportBreakdownItem]
    changes: CostChangeTree | None
    changes_unavailable_reason: None | ReportChangesUnavailableReason | str
    start_date: datetime.date
    end_date: datetime.date
    history_start_date: datetime.date | None
    comparison: None | ReportComparison
    comparison_history_start_date: datetime.date | None
    connections_without_hours: list[str]
    providers_without_cost_basis: list[ProviderUnstatedCost]
    forecast: None | ReportForecast
    forecast_groups: list[ReportGroupForecast] | None
    month_end_forecast: None | ReportMonthEndForecast
    change_points: list[ReportChangePoint] | None
    formula: None | ReportFormulaResult
    series_figures: list[ReportSeriesFigure]
    calculations: list[ReportCalculationFigure]
    kpi_calculation: None | ReportCalculationFigure
    data_through_date: datetime.date | None
    connections_billed_by_month: list[BilledThroughConnection]
    settled_through_date: datetime.date
    has_sample_data: bool
    unit_cost: None | ReportUnitCost
    resource_names: dict[str, str] | None
    account_names: dict[str, str] | None
    cluster_names: dict[str, str] | None
    connection_names: dict[str, str] | None
    commitment_names: dict[str, str] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_change_tree import CostChangeTree
        from ..models.report_calculation_figure import ReportCalculationFigure
        from ..models.report_comparison import ReportComparison
        from ..models.report_forecast import ReportForecast
        from ..models.report_formula_result import ReportFormulaResult
        from ..models.report_month_end_forecast import ReportMonthEndForecast
        from ..models.report_unit_cost import ReportUnitCost

        workspace_id = self.workspace_id

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        shared_cost_display: None | str
        shared_cost_display = self.shared_cost_display

        granularity = self.granularity

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

        summary = sent_object("summary", self.summary)

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        breakdown = []
        for breakdown_item_data in self.breakdown:
            breakdown_item = sent_object("breakdown_item_data", breakdown_item_data)

            breakdown.append(breakdown_item)

        changes: dict[str, Any] | None
        if isinstance(self.changes, (CostChangeTree, Mapping)):
            changes = sent_object("changes", self.changes)

        else:
            changes = self.changes

        changes_unavailable_reason: None | str
        changes_unavailable_reason = self.changes_unavailable_reason

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        comparison: dict[str, Any] | None
        if isinstance(self.comparison, (ReportComparison, Mapping)):
            comparison = sent_object("comparison", self.comparison)

        else:
            comparison = self.comparison

        comparison_history_start_date: None | str
        if isinstance(self.comparison_history_start_date, datetime.date):
            comparison_history_start_date = sent_day(
                "comparison_history_start_date", self.comparison_history_start_date
            )

        else:
            comparison_history_start_date = self.comparison_history_start_date

        connections_without_hours = self.connections_without_hours

        providers_without_cost_basis = []
        for providers_without_cost_basis_item_data in self.providers_without_cost_basis:
            providers_without_cost_basis_item = sent_object(
                "providers_without_cost_basis_item_data",
                providers_without_cost_basis_item_data,
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        forecast: dict[str, Any] | None
        if isinstance(self.forecast, (ReportForecast, Mapping)):
            forecast = sent_object("forecast", self.forecast)

        else:
            forecast = self.forecast

        forecast_groups: list[dict[str, Any]] | None
        if isinstance(self.forecast_groups, list):
            forecast_groups = []
            for forecast_groups_type_0_item_data in self.forecast_groups:
                forecast_groups_type_0_item = sent_object(
                    "forecast_groups_type_0_item_data", forecast_groups_type_0_item_data
                )

                forecast_groups.append(forecast_groups_type_0_item)

        else:
            forecast_groups = self.forecast_groups

        month_end_forecast: dict[str, Any] | None
        if isinstance(self.month_end_forecast, (ReportMonthEndForecast, Mapping)):
            month_end_forecast = sent_object(
                "month_end_forecast", self.month_end_forecast
            )

        else:
            month_end_forecast = self.month_end_forecast

        change_points: list[dict[str, Any]] | None
        if isinstance(self.change_points, list):
            change_points = []
            for change_points_type_0_item_data in self.change_points:
                change_points_type_0_item = sent_object(
                    "change_points_type_0_item_data", change_points_type_0_item_data
                )

                change_points.append(change_points_type_0_item)

        else:
            change_points = self.change_points

        formula: dict[str, Any] | None
        if isinstance(self.formula, (ReportFormulaResult, Mapping)):
            formula = sent_object("formula", self.formula)

        else:
            formula = self.formula

        series_figures = []
        for series_figures_item_data in self.series_figures:
            series_figures_item = sent_object(
                "series_figures_item_data", series_figures_item_data
            )

            series_figures.append(series_figures_item)

        calculations = []
        for calculations_item_data in self.calculations:
            calculations_item = sent_object(
                "calculations_item_data", calculations_item_data
            )

            calculations.append(calculations_item)

        kpi_calculation: dict[str, Any] | None
        if isinstance(self.kpi_calculation, (ReportCalculationFigure, Mapping)):
            kpi_calculation = sent_object("kpi_calculation", self.kpi_calculation)

        else:
            kpi_calculation = self.kpi_calculation

        data_through_date: None | str
        if isinstance(self.data_through_date, datetime.date):
            data_through_date = sent_day("data_through_date", self.data_through_date)

        else:
            data_through_date = self.data_through_date

        connections_billed_by_month = []
        for connections_billed_by_month_item_data in self.connections_billed_by_month:
            connections_billed_by_month_item = sent_object(
                "connections_billed_by_month_item_data",
                connections_billed_by_month_item_data,
            )

            connections_billed_by_month.append(connections_billed_by_month_item)

        settled_through_date = sent_day(
            "settled_through_date", self.settled_through_date
        )

        has_sample_data = self.has_sample_data

        unit_cost: dict[str, Any] | None
        if isinstance(self.unit_cost, (ReportUnitCost, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        resource_names: dict[str, str] | None
        resource_names = self.resource_names

        account_names: dict[str, str] | None
        account_names = self.account_names

        cluster_names: dict[str, str] | None
        cluster_names = self.cluster_names

        connection_names: dict[str, str] | None
        connection_names = self.connection_names

        commitment_names: dict[str, str] | None
        commitment_names = self.commitment_names

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "sharedCostDisplay": shared_cost_display,
                "granularity": granularity,
                "groupBy": group_by,
                "summary": summary,
                "series": series,
                "breakdown": breakdown,
                "changes": changes,
                "changesUnavailableReason": changes_unavailable_reason,
                "startDate": start_date,
                "endDate": end_date,
                "historyStartDate": history_start_date,
                "comparison": comparison,
                "comparisonHistoryStartDate": comparison_history_start_date,
                "connectionsWithoutHours": connections_without_hours,
                "providersWithoutCostBasis": providers_without_cost_basis,
                "forecast": forecast,
                "forecastGroups": forecast_groups,
                "monthEndForecast": month_end_forecast,
                "changePoints": change_points,
                "formula": formula,
                "seriesFigures": series_figures,
                "calculations": calculations,
                "kpiCalculation": kpi_calculation,
                "dataThroughDate": data_through_date,
                "connectionsBilledByMonth": connections_billed_by_month,
                "settledThroughDate": settled_through_date,
                "hasSampleData": has_sample_data,
                "unitCost": unit_cost,
                "resourceNames": resource_names,
                "accountNames": account_names,
                "clusterNames": cluster_names,
                "connectionNames": connection_names,
                "commitmentNames": commitment_names,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billed_through_connection import BilledThroughConnection
        from ..models.cost_change_tree import CostChangeTree
        from ..models.provider_unstated_cost import ProviderUnstatedCost
        from ..models.report_breakdown_item import ReportBreakdownItem
        from ..models.report_calculation_figure import ReportCalculationFigure
        from ..models.report_change_point import ReportChangePoint
        from ..models.report_comparison import ReportComparison
        from ..models.report_forecast import ReportForecast
        from ..models.report_formula_result import ReportFormulaResult
        from ..models.report_group_forecast import ReportGroupForecast
        from ..models.report_grouping import ReportGrouping
        from ..models.report_month_end_forecast import ReportMonthEndForecast
        from ..models.report_series_figure import ReportSeriesFigure
        from ..models.report_series_point import ReportSeriesPoint
        from ..models.report_summary import ReportSummary
        from ..models.report_unit_cost import ReportUnitCost

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        def _parse_shared_cost_display(data: object) -> None | SharedCostDisplay | str:
            if data is None:
                return data
            return cast(None | SharedCostDisplay | str, data)

        shared_cost_display = _parse_shared_cost_display(d.pop("sharedCostDisplay"))

        granularity = d.pop("granularity")

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

        summary = ReportSummary.from_dict(d.pop("summary"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportSeriesPoint.from_dict(series_item_data)

            series.append(series_item)

        breakdown = []
        _breakdown = d.pop("breakdown")
        for breakdown_item_data in _breakdown:
            breakdown_item = ReportBreakdownItem.from_dict(breakdown_item_data)

            breakdown.append(breakdown_item)

        def _parse_changes(data: object) -> CostChangeTree | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                changes_type_0 = CostChangeTree.from_dict(data)

                return changes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostChangeTree | None, data)

        changes = _parse_changes(d.pop("changes"))

        def _parse_changes_unavailable_reason(
            data: object,
        ) -> None | ReportChangesUnavailableReason | str:
            if data is None:
                return data
            return cast(None | ReportChangesUnavailableReason | str, data)

        changes_unavailable_reason = _parse_changes_unavailable_reason(
            d.pop("changesUnavailableReason")
        )

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_history_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_start_date_type_0 = datetime.date.fromisoformat(data)

                return history_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        history_start_date = _parse_history_start_date(d.pop("historyStartDate"))

        def _parse_comparison(data: object) -> None | ReportComparison:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                comparison_type_0 = ReportComparison.from_dict(data)

                return comparison_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportComparison, data)

        comparison = _parse_comparison(d.pop("comparison"))

        def _parse_comparison_history_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                comparison_history_start_date_type_0 = datetime.date.fromisoformat(data)

                return comparison_history_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        comparison_history_start_date = _parse_comparison_history_start_date(
            d.pop("comparisonHistoryStartDate")
        )

        connections_without_hours = cast(list[str], d.pop("connectionsWithoutHours"))

        providers_without_cost_basis = []
        _providers_without_cost_basis = d.pop("providersWithoutCostBasis")
        for providers_without_cost_basis_item_data in _providers_without_cost_basis:
            providers_without_cost_basis_item = ProviderUnstatedCost.from_dict(
                providers_without_cost_basis_item_data
            )

            providers_without_cost_basis.append(providers_without_cost_basis_item)

        def _parse_forecast(data: object) -> None | ReportForecast:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                forecast_type_0 = ReportForecast.from_dict(data)

                return forecast_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportForecast, data)

        forecast = _parse_forecast(d.pop("forecast"))

        def _parse_forecast_groups(data: object) -> list[ReportGroupForecast] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                forecast_groups_type_0 = []
                _forecast_groups_type_0 = data
                for forecast_groups_type_0_item_data in _forecast_groups_type_0:
                    forecast_groups_type_0_item = ReportGroupForecast.from_dict(
                        forecast_groups_type_0_item_data
                    )

                    forecast_groups_type_0.append(forecast_groups_type_0_item)

                return forecast_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGroupForecast] | None, data)

        forecast_groups = _parse_forecast_groups(d.pop("forecastGroups"))

        def _parse_month_end_forecast(data: object) -> None | ReportMonthEndForecast:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                month_end_forecast_type_0 = ReportMonthEndForecast.from_dict(data)

                return month_end_forecast_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportMonthEndForecast, data)

        month_end_forecast = _parse_month_end_forecast(d.pop("monthEndForecast"))

        def _parse_change_points(data: object) -> list[ReportChangePoint] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                change_points_type_0 = []
                _change_points_type_0 = data
                for change_points_type_0_item_data in _change_points_type_0:
                    change_points_type_0_item = ReportChangePoint.from_dict(
                        change_points_type_0_item_data
                    )

                    change_points_type_0.append(change_points_type_0_item)

                return change_points_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportChangePoint] | None, data)

        change_points = _parse_change_points(d.pop("changePoints"))

        def _parse_formula(data: object) -> None | ReportFormulaResult:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                formula_type_0 = ReportFormulaResult.from_dict(data)

                return formula_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportFormulaResult, data)

        formula = _parse_formula(d.pop("formula"))

        series_figures = []
        _series_figures = d.pop("seriesFigures")
        for series_figures_item_data in _series_figures:
            series_figures_item = ReportSeriesFigure.from_dict(series_figures_item_data)

            series_figures.append(series_figures_item)

        calculations = []
        _calculations = d.pop("calculations")
        for calculations_item_data in _calculations:
            calculations_item = ReportCalculationFigure.from_dict(
                calculations_item_data
            )

            calculations.append(calculations_item)

        def _parse_kpi_calculation(data: object) -> None | ReportCalculationFigure:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                kpi_calculation_type_0 = ReportCalculationFigure.from_dict(data)

                return kpi_calculation_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportCalculationFigure, data)

        kpi_calculation = _parse_kpi_calculation(d.pop("kpiCalculation"))

        def _parse_data_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                data_through_date_type_0 = datetime.date.fromisoformat(data)

                return data_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        data_through_date = _parse_data_through_date(d.pop("dataThroughDate"))

        connections_billed_by_month = []
        _connections_billed_by_month = d.pop("connectionsBilledByMonth")
        for connections_billed_by_month_item_data in _connections_billed_by_month:
            connections_billed_by_month_item = BilledThroughConnection.from_dict(
                connections_billed_by_month_item_data
            )

            connections_billed_by_month.append(connections_billed_by_month_item)

        settled_through_date = datetime.date.fromisoformat(d.pop("settledThroughDate"))

        has_sample_data = d.pop("hasSampleData")

        def _parse_unit_cost(data: object) -> None | ReportUnitCost:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = ReportUnitCost.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportUnitCost, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost"))

        def _parse_resource_names(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        resource_names = _parse_resource_names(d.pop("resourceNames"))

        def _parse_account_names(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        account_names = _parse_account_names(d.pop("accountNames"))

        def _parse_cluster_names(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        cluster_names = _parse_cluster_names(d.pop("clusterNames"))

        def _parse_connection_names(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        connection_names = _parse_connection_names(d.pop("connectionNames"))

        def _parse_commitment_names(data: object) -> dict[str, str] | None:
            if data is None:
                return data
            return cast(dict[str, str] | None, data)

        commitment_names = _parse_commitment_names(d.pop("commitmentNames"))

        cost_report_data = cls(
            workspace_id=workspace_id,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            shared_cost_display=shared_cost_display,
            granularity=granularity,
            group_by=group_by,
            summary=summary,
            series=series,
            breakdown=breakdown,
            changes=changes,
            changes_unavailable_reason=changes_unavailable_reason,
            start_date=start_date,
            end_date=end_date,
            history_start_date=history_start_date,
            comparison=comparison,
            comparison_history_start_date=comparison_history_start_date,
            connections_without_hours=connections_without_hours,
            providers_without_cost_basis=providers_without_cost_basis,
            forecast=forecast,
            forecast_groups=forecast_groups,
            month_end_forecast=month_end_forecast,
            change_points=change_points,
            formula=formula,
            series_figures=series_figures,
            calculations=calculations,
            kpi_calculation=kpi_calculation,
            data_through_date=data_through_date,
            connections_billed_by_month=connections_billed_by_month,
            settled_through_date=settled_through_date,
            has_sample_data=has_sample_data,
            unit_cost=unit_cost,
            resource_names=resource_names,
            account_names=account_names,
            cluster_names=cluster_names,
            connection_names=connection_names,
            commitment_names=commitment_names,
        )

        return cost_report_data
