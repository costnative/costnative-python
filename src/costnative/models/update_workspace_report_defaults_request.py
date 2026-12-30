from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_basis import CostBasis
from ..models.granularity import Granularity
from ..models.saved_date_range import SavedDateRange
from ..models.shared_cost_display import SharedCostDisplay
from ..models.workspace_comparison_mode import WorkspaceComparisonMode
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWorkspaceReportDefaultsRequest")


@_attrs_define
class UpdateWorkspaceReportDefaultsRequest:
    """
    Attributes:
        date_range (SavedDateRange | Unset): The window a new report opens with, as a named range such as `last30Days`.
            Left out, it stays as it is.
        granularity (Granularity | str | Unset): How a new report splits its cost over time, such as `day` or `month`.
            `hour` is refused with a `date_range` that can be longer than 31 days, with a comparison of
            `samePeriodLastYear`, and with any comparison of `lastMonth`, sent or already set. Left out, it stays as it is.
        include_credits (bool | Unset): Whether new reports count credits, such as promotional credits. Left out, it
            stays as it is.
        include_refunds (bool | Unset): Whether new reports count refunds and corrections. Left out, it stays as it is.
        include_tax (bool | Unset): Whether new reports count tax. Left out, it stays as it is.
        cost_basis (CostBasis | str | Unset): Which cost new reports count: `billed`, `effective`, `list` or
            `contracted`. Left out, it stays as it is.
        show_forecast (bool | Unset): Whether new reports show a forecast for the days to come. Left out, it stays as it
            is.
        comparison_mode (WorkspaceComparisonMode | Unset): What new reports show beside their window: `previousPeriod`,
            `samePeriodLastYear` or `none`. Left out, it stays as it is.
        show_estimates (bool | Unset): Whether new reports show, beside the billed cost, an estimate for the days a
            connection billed by the month has not billed yet, and whether the workspace's forecast (`/v1/costs/forecast`)
            counts it. Left out, it stays as it is.
        shared_cost_display (SharedCostDisplay | str | Unset): How new reports grouped by `segment` show shared cost:
            `split` divides each shared segment's cost between the other segments, and `shownOnItsOwn` leaves it as
            unallocated cost. Left out, it stays as it is.
        saved_filter_id (None | str | Unset): The saved filter of the workspace that a new report in Costnative opens
            with, unless the member's team sets another. Members can take it off, so it does not limit what they see, and a
            report created through the API does not take it. Null removes it. Left out, it stays as it is.
    """

    date_range: SavedDateRange | Unset = UNSET
    granularity: Granularity | str | Unset = UNSET
    include_credits: bool | Unset = UNSET
    include_refunds: bool | Unset = UNSET
    include_tax: bool | Unset = UNSET
    cost_basis: CostBasis | str | Unset = UNSET
    show_forecast: bool | Unset = UNSET
    comparison_mode: WorkspaceComparisonMode | Unset = UNSET
    show_estimates: bool | Unset = UNSET
    shared_cost_display: SharedCostDisplay | str | Unset = UNSET
    saved_filter_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date_range: str | Unset = UNSET
        if not isinstance(self.date_range, Unset):
            date_range = self.date_range.value

        granularity = self.granularity

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        cost_basis = self.cost_basis

        show_forecast = self.show_forecast

        comparison_mode: str | Unset = UNSET
        if not isinstance(self.comparison_mode, Unset):
            comparison_mode = self.comparison_mode.value

        show_estimates = self.show_estimates

        shared_cost_display = self.shared_cost_display

        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if date_range is not UNSET:
            field_dict["dateRange"] = date_range
        if granularity is not UNSET:
            field_dict["granularity"] = granularity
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
        if comparison_mode is not UNSET:
            field_dict["comparisonMode"] = comparison_mode
        if show_estimates is not UNSET:
            field_dict["showEstimates"] = show_estimates
        if shared_cost_display is not UNSET:
            field_dict["sharedCostDisplay"] = shared_cost_display
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _date_range = d.pop("dateRange", UNSET)
        date_range: SavedDateRange | Unset
        if isinstance(_date_range, Unset):
            date_range = UNSET
        else:
            date_range = SavedDateRange(_date_range)

        granularity = d.pop("granularity", UNSET)

        include_credits = d.pop("includeCredits", UNSET)

        include_refunds = d.pop("includeRefunds", UNSET)

        include_tax = d.pop("includeTax", UNSET)

        cost_basis = d.pop("costBasis", UNSET)

        show_forecast = d.pop("showForecast", UNSET)

        _comparison_mode = d.pop("comparisonMode", UNSET)
        comparison_mode: WorkspaceComparisonMode | Unset
        if isinstance(_comparison_mode, Unset):
            comparison_mode = UNSET
        else:
            comparison_mode = WorkspaceComparisonMode(_comparison_mode)

        show_estimates = d.pop("showEstimates", UNSET)

        shared_cost_display = d.pop("sharedCostDisplay", UNSET)

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        update_workspace_report_defaults_request = cls(
            date_range=date_range,
            granularity=granularity,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            cost_basis=cost_basis,
            show_forecast=show_forecast,
            comparison_mode=comparison_mode,
            show_estimates=show_estimates,
            shared_cost_display=shared_cost_display,
            saved_filter_id=saved_filter_id,
        )

        return update_workspace_report_defaults_request
