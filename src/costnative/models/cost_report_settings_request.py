from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_measure import CostMeasure
from ..models.shared_cost_display import SharedCostDisplay
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cost_report_comparison_request import CostReportComparisonRequest
    from ..models.cost_report_series_request import CostReportSeriesRequest
    from ..models.cost_report_unit_cost_request import CostReportUnitCostRequest
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="CostReportSettingsRequest")


@_attrs_define
class CostReportSettingsRequest:
    """
    Attributes:
        include_credits (bool | None | Unset): Whether the report counts credits, such as promotional credits. Left out,
            it is the workspace's default.
        include_refunds (bool | None | Unset): Whether the report counts refunds and corrections. Left out, it is the
            workspace's default.
        include_tax (bool | None | Unset): Whether the report counts tax. Left out, it is the workspace's default.
        cost_basis (CostBasis | str | None | Unset): Which cost the report counts: `billed`, `effective`, `list` or
            `contracted`. `list` and `contracted` count only cost whose source states them, and the report data's
            `providersWithoutCostBasis` names the rest. Left out, it is the workspace's default.
        show_forecast (bool | None | Unset): Whether the report shows a forecast for the days to come. Left out, it is
            the workspace's default.
        measure (CostMeasure | str | None | Unset): What the report measures: `cost`, `usage` (the quantity used, each
            unit on its own), `normalizedUsage` (AWS EC2 and RDS instance hours weighted by instance size) or `count`
            (resources, or the distinct values of `count_of`). `count` has no `cumulative` bin. Left out, it is `cost`.
        count_of (None | ReportGroupingRequest | Unset): The dimension whose distinct values a `count` counts in each
            group, such as `subAccount` for accounts per team. Any dimension but `segment` and `resourceId`, and only with
            `count`. Left out, it counts resources.
        unit_cost (CostReportUnitCostRequest | None | Unset): The business metric the report shows beside its cost, and
            how. In any bin but `cumulative`, in an `hour` bin only with a metric that has hourly values, and not beside a
            formula. Left out, the report shows none.
        comparison (CostReportComparisonRequest | None | Unset): The other window the report is shown beside. Left out,
            it is the one the workspace's defaults name.
        show_estimates (bool | None | Unset): Whether the report shows, beside the billed cost, an estimate for the days
            a connection billed by the month has not billed yet. The API's report data holds the estimates only when asked
            with `includeEstimates=true`. Left out, it is the workspace's default.
        show_change_points (bool | None | Unset): Whether the report marks where its total moved to a new level and
            stayed there. Left out, it is `false`.
        change_points_ignore_weekends (bool | None | Unset): Whether the change points of a daily report leave out
            Saturdays and Sundays. Needs `show_change_points`. Left out, it is `false`.
        series (list[CostReportSeriesRequest] | None | Unset): Further series beside the report's own, for `formula` to
            name. The report's own is `A`. At most 5.
        formula (None | str | Unset): What the report charts over its series, such as `(A + B) / C`: the letters `A` to
            `F`, numbers, `+ - * /` and parentheses. Series that are added or subtracted have the same unit. Not in a
            `cumulative` bin or beside a unit cost metric. Spaces around it are dropped, and a blank one is refused. At most
            200 characters.
        forecast_by_group (bool | None | Unset): Whether a `line` chart also forecasts each group it draws, from that
            group's own history. Needs `show_forecast`. Left out, it is `false`.
        shared_cost_display (None | SharedCostDisplay | str | Unset): How a report grouped by `segment` shows shared
            cost: `split` divides each shared segment's cost between the other segments by its own method, and
            `shownOnItsOwn` leaves it as unallocated cost. `split` is refused without the `segment` grouping. Left out, it
            is the workspace's default on a report grouped by `segment`.
    """

    include_credits: bool | None | Unset = UNSET
    include_refunds: bool | None | Unset = UNSET
    include_tax: bool | None | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET
    show_forecast: bool | None | Unset = UNSET
    measure: CostMeasure | str | None | Unset = UNSET
    count_of: None | ReportGroupingRequest | Unset = UNSET
    unit_cost: CostReportUnitCostRequest | None | Unset = UNSET
    comparison: CostReportComparisonRequest | None | Unset = UNSET
    show_estimates: bool | None | Unset = UNSET
    show_change_points: bool | None | Unset = UNSET
    change_points_ignore_weekends: bool | None | Unset = UNSET
    series: list[CostReportSeriesRequest] | None | Unset = UNSET
    formula: None | str | Unset = UNSET
    forecast_by_group: bool | None | Unset = UNSET
    shared_cost_display: None | SharedCostDisplay | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_report_comparison_request import CostReportComparisonRequest
        from ..models.cost_report_unit_cost_request import CostReportUnitCostRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        include_credits: bool | None | Unset
        if isinstance(self.include_credits, Unset):
            include_credits = UNSET
        else:
            include_credits = self.include_credits

        include_refunds: bool | None | Unset
        if isinstance(self.include_refunds, Unset):
            include_refunds = UNSET
        else:
            include_refunds = self.include_refunds

        include_tax: bool | None | Unset
        if isinstance(self.include_tax, Unset):
            include_tax = UNSET
        else:
            include_tax = self.include_tax

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        show_forecast: bool | None | Unset
        if isinstance(self.show_forecast, Unset):
            show_forecast = UNSET
        else:
            show_forecast = self.show_forecast

        measure: None | str | Unset
        if isinstance(self.measure, Unset):
            measure = UNSET
        else:
            measure = self.measure

        count_of: dict[str, Any] | None | Unset
        if isinstance(self.count_of, Unset):
            count_of = UNSET
        elif isinstance(self.count_of, (ReportGroupingRequest, Mapping)):
            count_of = sent_object("count_of", self.count_of)

        else:
            count_of = self.count_of

        unit_cost: dict[str, Any] | None | Unset
        if isinstance(self.unit_cost, Unset):
            unit_cost = UNSET
        elif isinstance(self.unit_cost, (CostReportUnitCostRequest, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        comparison: dict[str, Any] | None | Unset
        if isinstance(self.comparison, Unset):
            comparison = UNSET
        elif isinstance(self.comparison, (CostReportComparisonRequest, Mapping)):
            comparison = sent_object("comparison", self.comparison)

        else:
            comparison = self.comparison

        show_estimates: bool | None | Unset
        if isinstance(self.show_estimates, Unset):
            show_estimates = UNSET
        else:
            show_estimates = self.show_estimates

        show_change_points: bool | None | Unset
        if isinstance(self.show_change_points, Unset):
            show_change_points = UNSET
        else:
            show_change_points = self.show_change_points

        change_points_ignore_weekends: bool | None | Unset
        if isinstance(self.change_points_ignore_weekends, Unset):
            change_points_ignore_weekends = UNSET
        else:
            change_points_ignore_weekends = self.change_points_ignore_weekends

        series: list[dict[str, Any]] | None | Unset
        if isinstance(self.series, Unset):
            series = UNSET
        elif isinstance(self.series, list):
            series = []
            for series_type_0_item_data in self.series:
                series_type_0_item = sent_object(
                    "series_type_0_item_data", series_type_0_item_data
                )

                series.append(series_type_0_item)

        else:
            series = self.series

        formula: None | str | Unset
        if isinstance(self.formula, Unset):
            formula = UNSET
        else:
            formula = self.formula

        forecast_by_group: bool | None | Unset
        if isinstance(self.forecast_by_group, Unset):
            forecast_by_group = UNSET
        else:
            forecast_by_group = self.forecast_by_group

        shared_cost_display: None | str | Unset
        if isinstance(self.shared_cost_display, Unset):
            shared_cost_display = UNSET
        else:
            shared_cost_display = self.shared_cost_display

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if include_credits is not UNSET:
            field_dict["includeCredits"] = include_credits
        if include_refunds is not UNSET:
            field_dict["includeRefunds"] = include_refunds
        if include_tax is not UNSET:
            field_dict["includeTax"] = include_tax
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis
        if show_forecast is not UNSET:
            field_dict["showForecast"] = show_forecast
        if measure is not UNSET:
            field_dict["measure"] = measure
        if count_of is not UNSET:
            field_dict["countOf"] = count_of
        if unit_cost is not UNSET:
            field_dict["unitCost"] = unit_cost
        if comparison is not UNSET:
            field_dict["comparison"] = comparison
        if show_estimates is not UNSET:
            field_dict["showEstimates"] = show_estimates
        if show_change_points is not UNSET:
            field_dict["showChangePoints"] = show_change_points
        if change_points_ignore_weekends is not UNSET:
            field_dict["changePointsIgnoreWeekends"] = change_points_ignore_weekends
        if series is not UNSET:
            field_dict["series"] = series
        if formula is not UNSET:
            field_dict["formula"] = formula
        if forecast_by_group is not UNSET:
            field_dict["forecastByGroup"] = forecast_by_group
        if shared_cost_display is not UNSET:
            field_dict["sharedCostDisplay"] = shared_cost_display

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_report_comparison_request import CostReportComparisonRequest
        from ..models.cost_report_series_request import CostReportSeriesRequest
        from ..models.cost_report_unit_cost_request import CostReportUnitCostRequest
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)

        def _parse_include_credits(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_credits = _parse_include_credits(d.pop("includeCredits", UNSET))

        def _parse_include_refunds(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_refunds = _parse_include_refunds(d.pop("includeRefunds", UNSET))

        def _parse_include_tax(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        include_tax = _parse_include_tax(d.pop("includeTax", UNSET))

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        def _parse_show_forecast(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_forecast = _parse_show_forecast(d.pop("showForecast", UNSET))

        def _parse_measure(data: object) -> CostMeasure | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostMeasure | str | None | Unset, data)

        measure = _parse_measure(d.pop("measure", UNSET))

        def _parse_count_of(data: object) -> None | ReportGroupingRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGroupingRequest.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGroupingRequest | Unset, data)

        count_of = _parse_count_of(d.pop("countOf", UNSET))

        def _parse_unit_cost(data: object) -> CostReportUnitCostRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = CostReportUnitCostRequest.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportUnitCostRequest | None | Unset, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost", UNSET))

        def _parse_comparison(
            data: object,
        ) -> CostReportComparisonRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                comparison_type_0 = CostReportComparisonRequest.from_dict(data)

                return comparison_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportComparisonRequest | None | Unset, data)

        comparison = _parse_comparison(d.pop("comparison", UNSET))

        def _parse_show_estimates(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_estimates = _parse_show_estimates(d.pop("showEstimates", UNSET))

        def _parse_show_change_points(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_change_points = _parse_show_change_points(d.pop("showChangePoints", UNSET))

        def _parse_change_points_ignore_weekends(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        change_points_ignore_weekends = _parse_change_points_ignore_weekends(
            d.pop("changePointsIgnoreWeekends", UNSET)
        )

        def _parse_series(data: object) -> list[CostReportSeriesRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                series_type_0 = []
                _series_type_0 = data
                for series_type_0_item_data in _series_type_0:
                    series_type_0_item = CostReportSeriesRequest.from_dict(
                        series_type_0_item_data
                    )

                    series_type_0.append(series_type_0_item)

                return series_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CostReportSeriesRequest] | None | Unset, data)

        series = _parse_series(d.pop("series", UNSET))

        def _parse_formula(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula = _parse_formula(d.pop("formula", UNSET))

        def _parse_forecast_by_group(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        forecast_by_group = _parse_forecast_by_group(d.pop("forecastByGroup", UNSET))

        def _parse_shared_cost_display(
            data: object,
        ) -> None | SharedCostDisplay | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | SharedCostDisplay | str | Unset, data)

        shared_cost_display = _parse_shared_cost_display(
            d.pop("sharedCostDisplay", UNSET)
        )

        cost_report_settings_request = cls(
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

        return cost_report_settings_request
