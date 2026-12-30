from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_measure import CostMeasure
from ..models.shared_cost_display import SharedCostDisplay

if TYPE_CHECKING:
    from ..models.cost_report_comparison import CostReportComparison
    from ..models.cost_report_series import CostReportSeries
    from ..models.cost_report_unit_cost import CostReportUnitCost
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostReportSettings")


@_attrs_define
class CostReportSettings:
    """
    Attributes:
        include_credits (bool): Whether the report counts credits, such as promotional credits.
        include_refunds (bool): Whether the report counts refunds and corrections.
        include_tax (bool): Whether the report counts tax.
        cost_basis (CostBasis | str): Which cost the report counts: `billed`, `effective`, `list` or `contracted`.
        show_forecast (bool): Whether the report shows a forecast for the days to come.
        measure (CostMeasure | str): What the report measures: `cost`, `usage` (the quantity used, each unit on its
            own), `normalizedUsage` (AWS EC2 and RDS instance hours weighted by instance size) or `count` (resources, or the
            distinct values of `count_of`).
        count_of (None | ReportGrouping): The dimension whose distinct values a `count` counts in each group. Null when
            it counts resources, and for any other measure.
        unit_cost (CostReportUnitCost | None): The business metric the report shows beside its cost, and how. Null when
            it shows none.
        comparison (CostReportComparison): The other window the report is shown beside.
        show_estimates (bool): Whether the report shows, beside the billed cost, an estimate for the days a connection
            billed by the month has not billed yet. The API's report data holds the estimates only when asked with
            `includeEstimates=true`.
        show_change_points (bool): Whether the report marks where its total moved to a new level and stayed there.
        change_points_ignore_weekends (bool): Whether the change points of a daily report leave out Saturdays and
            Sundays.
        series (list[CostReportSeries]): Further series beside the report's own, for `formula` to name. The report's own
            is `A`. Empty when there are none.
        formula (None | str): What the report charts over its series, such as `(A + B) / C`. Null when it charts no
            formula.
        forecast_by_group (bool): Whether a `line` chart also forecasts each group it draws.
        shared_cost_display (SharedCostDisplay | str): How the report shows shared cost: `split` between the segments it
            is grouped by, or `shownOnItsOwn` as unallocated cost, which a report not grouped by `segment` always is.
    """

    include_credits: bool
    include_refunds: bool
    include_tax: bool
    cost_basis: CostBasis | str
    show_forecast: bool
    measure: CostMeasure | str
    count_of: None | ReportGrouping
    unit_cost: CostReportUnitCost | None
    comparison: CostReportComparison
    show_estimates: bool
    show_change_points: bool
    change_points_ignore_weekends: bool
    series: list[CostReportSeries]
    formula: None | str
    forecast_by_group: bool
    shared_cost_display: SharedCostDisplay | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_report_unit_cost import CostReportUnitCost
        from ..models.report_grouping import ReportGrouping

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        cost_basis = self.cost_basis

        show_forecast = self.show_forecast

        measure = self.measure

        count_of: dict[str, Any] | None
        if isinstance(self.count_of, (ReportGrouping, Mapping)):
            count_of = sent_object("count_of", self.count_of)

        else:
            count_of = self.count_of

        unit_cost: dict[str, Any] | None
        if isinstance(self.unit_cost, (CostReportUnitCost, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        comparison = sent_object("comparison", self.comparison)

        show_estimates = self.show_estimates

        show_change_points = self.show_change_points

        change_points_ignore_weekends = self.change_points_ignore_weekends

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        formula: None | str
        formula = self.formula

        forecast_by_group = self.forecast_by_group

        shared_cost_display = self.shared_cost_display

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
                "showForecast": show_forecast,
                "measure": measure,
                "countOf": count_of,
                "unitCost": unit_cost,
                "comparison": comparison,
                "showEstimates": show_estimates,
                "showChangePoints": show_change_points,
                "changePointsIgnoreWeekends": change_points_ignore_weekends,
                "series": series,
                "formula": formula,
                "forecastByGroup": forecast_by_group,
                "sharedCostDisplay": shared_cost_display,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_comparison import CostReportComparison
        from ..models.cost_report_series import CostReportSeries
        from ..models.cost_report_unit_cost import CostReportUnitCost
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)
        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        cost_basis = d.pop("costBasis")

        show_forecast = d.pop("showForecast")

        measure = d.pop("measure")

        def _parse_count_of(data: object) -> None | ReportGrouping:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGrouping.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGrouping, data)

        count_of = _parse_count_of(d.pop("countOf"))

        def _parse_unit_cost(data: object) -> CostReportUnitCost | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = CostReportUnitCost.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportUnitCost | None, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost"))

        comparison = CostReportComparison.from_dict(d.pop("comparison"))

        show_estimates = d.pop("showEstimates")

        show_change_points = d.pop("showChangePoints")

        change_points_ignore_weekends = d.pop("changePointsIgnoreWeekends")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = CostReportSeries.from_dict(series_item_data)

            series.append(series_item)

        def _parse_formula(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        formula = _parse_formula(d.pop("formula"))

        forecast_by_group = d.pop("forecastByGroup")

        shared_cost_display = d.pop("sharedCostDisplay")

        cost_report_settings = cls(
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            cost_basis=cost_basis,
            show_forecast=show_forecast,
            measure=measure,
            count_of=count_of,
            unit_cost=unit_cost,
            comparison=comparison,
            show_estimates=show_estimates,
            show_change_points=show_change_points,
            change_points_ignore_weekends=change_points_ignore_weekends,
            series=series,
            formula=formula,
            forecast_by_group=forecast_by_group,
            shared_cost_display=shared_cost_display,
        )

        return cost_report_settings
