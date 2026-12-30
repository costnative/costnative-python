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
    from ..models.report_grouping_request import ReportGroupingRequest
    from ..models.update_cost_report_unit_cost_request import (
        UpdateCostReportUnitCostRequest,
    )


T = TypeVar("T", bound="UpdateCostReportSettingsRequest")


@_attrs_define
class UpdateCostReportSettingsRequest:
    """
    Attributes:
        include_credits (bool | Unset): Whether the report counts credits, such as promotional credits. Left out, it
            stays as it is.
        include_refunds (bool | Unset): Whether the report counts refunds and corrections. Left out, it stays as it is.
        include_tax (bool | Unset): Whether the report counts tax. Left out, it stays as it is.
        cost_basis (CostBasis | str | Unset): Which cost the report counts: `billed`, `effective`, `list` or
            `contracted`. `list` and `contracted` count only cost whose source states them, and the report data's
            `providersWithoutCostBasis` names the rest. Left out, it stays as it is.
        show_forecast (bool | Unset): Whether the report shows a forecast for the days to come. `false` also turns off
            `forecast_by_group`. Left out, it stays as it is.
        measure (CostMeasure | str | Unset): What the report measures: `cost`, `usage` (the quantity used, each unit on
            its own), `normalizedUsage` (AWS EC2 and RDS instance hours weighted by instance size) or `count` (resources, or
            the distinct values of `count_of`). `count` has no `cumulative` bin. Left out, it stays as it is.
        count_of (None | ReportGroupingRequest | Unset): The dimension whose distinct values a `count` counts in each
            group, such as `subAccount` for accounts per team. Any dimension but `segment` and `resourceId`, and only with
            `count`. Null counts resources. Left out, it stays as it is.
        unit_cost (None | Unset | UpdateCostReportUnitCostRequest): The business metric the report shows beside its
            cost, and how. In any bin but `cumulative`, in an `hour` bin only with a metric that has hourly values, and not
            beside a formula. A field left out stays as it is. Null removes it.
        comparison (CostReportComparisonRequest | Unset): The other window the report is shown beside. It is replaced
            whole, since its days belong to its mode. Left out, it stays as it is.
        show_estimates (bool | Unset): Whether the report shows, beside the billed cost, an estimate for the days a
            connection billed by the month has not billed yet. The API's report data holds the estimates only when asked
            with `includeEstimates=true`. Left out, it stays as it is.
        show_change_points (bool | Unset): Whether the report marks where its total moved to a new level and stayed
            there. `false` also turns off `change_points_ignore_weekends`. Left out, it stays as it is.
        change_points_ignore_weekends (bool | Unset): Whether the change points of a daily report leave out Saturdays
            and Sundays. Needs `show_change_points`. Left out, it stays as it is.
        series (list[CostReportSeriesRequest] | Unset): Further series beside the report's own, for `formula` to name.
            The report's own is `A`. An empty list removes them all. Left out, they stay as they are. At most 5.
        formula (None | str | Unset): What the report charts over its series, such as `(A + B) / C`: the letters `A` to
            `F`, numbers, `+ - * /` and parentheses. Series that are added or subtracted have the same unit. Not in a
            `cumulative` bin or beside a unit cost metric. Spaces around it are dropped, and a blank one is refused. Null
            removes it. Left out, it stays as it is. At most 200 characters.
        forecast_by_group (bool | Unset): Whether a `line` chart also forecasts each group it draws, from that group's
            own history. Needs `show_forecast`. Left out, it stays as it is.
        shared_cost_display (SharedCostDisplay | str | Unset): How a report grouped by `segment` shows shared cost:
            `split` divides each shared segment's cost between the other segments by its own method, and `shownOnItsOwn`
            leaves it as unallocated cost. `split` is refused without the `segment` grouping. Taking `segment` off the
            report's grouping sets it to `shownOnItsOwn`. Left out, it stays as it is, and a report this change groups by
            `segment` takes the workspace's default.
    """

    include_credits: bool | Unset = UNSET
    include_refunds: bool | Unset = UNSET
    include_tax: bool | Unset = UNSET
    cost_basis: CostBasis | str | Unset = UNSET
    show_forecast: bool | Unset = UNSET
    measure: CostMeasure | str | Unset = UNSET
    count_of: None | ReportGroupingRequest | Unset = UNSET
    unit_cost: None | Unset | UpdateCostReportUnitCostRequest = UNSET
    comparison: CostReportComparisonRequest | Unset = UNSET
    show_estimates: bool | Unset = UNSET
    show_change_points: bool | Unset = UNSET
    change_points_ignore_weekends: bool | Unset = UNSET
    series: list[CostReportSeriesRequest] | Unset = UNSET
    formula: None | str | Unset = UNSET
    forecast_by_group: bool | Unset = UNSET
    shared_cost_display: SharedCostDisplay | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping_request import ReportGroupingRequest
        from ..models.update_cost_report_unit_cost_request import (
            UpdateCostReportUnitCostRequest,
        )

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        cost_basis = self.cost_basis

        show_forecast = self.show_forecast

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
        elif isinstance(self.unit_cost, (UpdateCostReportUnitCostRequest, Mapping)):
            unit_cost = sent_object("unit_cost", self.unit_cost)

        else:
            unit_cost = self.unit_cost

        comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.comparison, Unset):
            comparison = sent_object("comparison", self.comparison)

        show_estimates = self.show_estimates

        show_change_points = self.show_change_points

        change_points_ignore_weekends = self.change_points_ignore_weekends

        series: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.series, Unset):
            series = []
            for series_item_data in self.series:
                series_item = sent_object("series_item_data", series_item_data)

                series.append(series_item)

        formula: None | str | Unset
        if isinstance(self.formula, Unset):
            formula = UNSET
        else:
            formula = self.formula

        forecast_by_group = self.forecast_by_group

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
        from ..models.report_grouping_request import ReportGroupingRequest
        from ..models.update_cost_report_unit_cost_request import (
            UpdateCostReportUnitCostRequest,
        )

        d = dict(src_dict)
        include_credits = d.pop("includeCredits", UNSET)

        include_refunds = d.pop("includeRefunds", UNSET)

        include_tax = d.pop("includeTax", UNSET)

        cost_basis = d.pop("costBasis", UNSET)

        show_forecast = d.pop("showForecast", UNSET)

        measure = d.pop("measure", UNSET)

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

        def _parse_unit_cost(
            data: object,
        ) -> None | Unset | UpdateCostReportUnitCostRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                unit_cost_type_0 = UpdateCostReportUnitCostRequest.from_dict(data)

                return unit_cost_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateCostReportUnitCostRequest, data)

        unit_cost = _parse_unit_cost(d.pop("unitCost", UNSET))

        _comparison = d.pop("comparison", UNSET)
        comparison: CostReportComparisonRequest | Unset
        if isinstance(_comparison, Unset):
            comparison = UNSET
        else:
            comparison = CostReportComparisonRequest.from_dict(_comparison)

        show_estimates = d.pop("showEstimates", UNSET)

        show_change_points = d.pop("showChangePoints", UNSET)

        change_points_ignore_weekends = d.pop("changePointsIgnoreWeekends", UNSET)

        _series = d.pop("series", UNSET)
        series: list[CostReportSeriesRequest] | Unset = UNSET
        if _series is not UNSET:
            series = []
            for series_item_data in _series:
                series_item = CostReportSeriesRequest.from_dict(series_item_data)

                series.append(series_item)

        def _parse_formula(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        formula = _parse_formula(d.pop("formula", UNSET))

        forecast_by_group = d.pop("forecastByGroup", UNSET)

        shared_cost_display = d.pop("sharedCostDisplay", UNSET)

        update_cost_report_settings_request = cls(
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

        return update_cost_report_settings_request
