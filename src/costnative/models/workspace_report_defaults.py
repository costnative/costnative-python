from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.comparison_mode import ComparisonMode
from ..models.cost_basis import CostBasis
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.shared_cost_display import SharedCostDisplay

T = TypeVar("T", bound="WorkspaceReportDefaults")


@_attrs_define
class WorkspaceReportDefaults:
    """
    Attributes:
        date_range (DateRange | str): The window a new report opens with, as a named range such as `last30Days`. Never
            `custom`.
        granularity (Granularity | str): How a new report splits its cost over time, such as `day`, `month` or
            `cumulative`, a running total.
        include_credits (bool): Whether new reports count credits, such as promotional credits.
        include_refunds (bool): Whether new reports count refunds and corrections.
        include_tax (bool): Whether new reports count tax.
        cost_basis (CostBasis | str): Which cost new reports count: `billed`, `effective`, `list` or `contracted`.
        show_forecast (bool): Whether new reports show a forecast for the days to come.
        comparison_mode (ComparisonMode | str): What new reports show beside their window: `previousPeriod`,
            `samePeriodLastYear` or `none`.
        show_estimates (bool): Whether new reports show, beside the billed cost, an estimate for the days a connection
            billed by the month has not billed yet, and whether the workspace's forecast (`/v1/costs/forecast`) counts it.
        shared_cost_display (SharedCostDisplay | str): How new reports grouped by `segment` show shared cost: `split`
            between the segments, or `shownOnItsOwn` as unallocated cost.
        saved_filter_id (None | str): The saved filter of the workspace that a new report in Costnative opens with,
            unless the member's team sets another. Members can take it off, so it does not limit what they see, and a report
            created through the API does not take it. Null when there is none.
    """

    date_range: DateRange | str
    granularity: Granularity | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    cost_basis: CostBasis | str
    show_forecast: bool
    comparison_mode: ComparisonMode | str
    show_estimates: bool
    shared_cost_display: SharedCostDisplay | str
    saved_filter_id: None | str

    def to_dict(self) -> dict[str, Any]:
        date_range = self.date_range

        granularity = self.granularity

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        cost_basis = self.cost_basis

        show_forecast = self.show_forecast

        comparison_mode = self.comparison_mode

        show_estimates = self.show_estimates

        shared_cost_display = self.shared_cost_display

        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dateRange": date_range,
                "granularity": granularity,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "costBasis": cost_basis,
                "showForecast": show_forecast,
                "comparisonMode": comparison_mode,
                "showEstimates": show_estimates,
                "sharedCostDisplay": shared_cost_display,
                "savedFilterId": saved_filter_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date_range = d.pop("dateRange")

        granularity = d.pop("granularity")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        cost_basis = d.pop("costBasis")

        show_forecast = d.pop("showForecast")

        comparison_mode = d.pop("comparisonMode")

        show_estimates = d.pop("showEstimates")

        shared_cost_display = d.pop("sharedCostDisplay")

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        workspace_report_defaults = cls(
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

        return workspace_report_defaults
