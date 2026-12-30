from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.budget_widget_request import BudgetWidgetRequest
    from ..models.cost_report_widget_request import CostReportWidgetRequest
    from ..models.savings_view_widget_request import SavingsViewWidgetRequest
    from ..models.text_widget_request import TextWidgetRequest
    from ..models.widget_position_request import WidgetPositionRequest


T = TypeVar("T", bound="CreateDashboardWidgetRequest")


@_attrs_define
class CreateDashboardWidgetRequest:
    """
    Attributes:
        title (str): The widget's title. At most 200 characters.
        position (WidgetPositionRequest): Where the widget sits on the dashboard's grid.
        cost_report (CostReportWidgetRequest | None | Unset): A saved cost report to show. A widget names exactly one of
            this, `budget`, `savings_view` and `text`.
        budget (BudgetWidgetRequest | None | Unset): A budget to show. A widget names exactly one of this,
            `cost_report`, `savings_view` and `text`.
        savings_view (None | SavingsViewWidgetRequest | Unset): A savings view to show. A widget names exactly one of
            this, `cost_report`, `budget` and `text`.
        text (None | TextWidgetRequest | Unset): Words to show. A widget names exactly one of this, `cost_report`,
            `budget` and `savings_view`.
    """

    title: str
    position: WidgetPositionRequest
    cost_report: CostReportWidgetRequest | None | Unset = UNSET
    budget: BudgetWidgetRequest | None | Unset = UNSET
    savings_view: None | SavingsViewWidgetRequest | Unset = UNSET
    text: None | TextWidgetRequest | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_widget_request import BudgetWidgetRequest
        from ..models.cost_report_widget_request import CostReportWidgetRequest
        from ..models.savings_view_widget_request import SavingsViewWidgetRequest
        from ..models.text_widget_request import TextWidgetRequest

        title = self.title

        position = sent_object("position", self.position)

        cost_report: dict[str, Any] | None | Unset
        if isinstance(self.cost_report, Unset):
            cost_report = UNSET
        elif isinstance(self.cost_report, (CostReportWidgetRequest, Mapping)):
            cost_report = sent_object("cost_report", self.cost_report)

        else:
            cost_report = self.cost_report

        budget: dict[str, Any] | None | Unset
        if isinstance(self.budget, Unset):
            budget = UNSET
        elif isinstance(self.budget, (BudgetWidgetRequest, Mapping)):
            budget = sent_object("budget", self.budget)

        else:
            budget = self.budget

        savings_view: dict[str, Any] | None | Unset
        if isinstance(self.savings_view, Unset):
            savings_view = UNSET
        elif isinstance(self.savings_view, (SavingsViewWidgetRequest, Mapping)):
            savings_view = sent_object("savings_view", self.savings_view)

        else:
            savings_view = self.savings_view

        text: dict[str, Any] | None | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        elif isinstance(self.text, (TextWidgetRequest, Mapping)):
            text = sent_object("text", self.text)

        else:
            text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "title": title,
                "position": position,
            }
        )
        if cost_report is not UNSET:
            field_dict["costReport"] = cost_report
        if budget is not UNSET:
            field_dict["budget"] = budget
        if savings_view is not UNSET:
            field_dict["savingsView"] = savings_view
        if text is not UNSET:
            field_dict["text"] = text

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_widget_request import BudgetWidgetRequest
        from ..models.cost_report_widget_request import CostReportWidgetRequest
        from ..models.savings_view_widget_request import SavingsViewWidgetRequest
        from ..models.text_widget_request import TextWidgetRequest
        from ..models.widget_position_request import WidgetPositionRequest

        d = dict(src_dict)
        title = d.pop("title")

        position = WidgetPositionRequest.from_dict(d.pop("position"))

        def _parse_cost_report(data: object) -> CostReportWidgetRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_report_type_0 = CostReportWidgetRequest.from_dict(data)

                return cost_report_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportWidgetRequest | None | Unset, data)

        cost_report = _parse_cost_report(d.pop("costReport", UNSET))

        def _parse_budget(data: object) -> BudgetWidgetRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                budget_type_0 = BudgetWidgetRequest.from_dict(data)

                return budget_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetWidgetRequest | None | Unset, data)

        budget = _parse_budget(d.pop("budget", UNSET))

        def _parse_savings_view(
            data: object,
        ) -> None | SavingsViewWidgetRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                savings_view_type_0 = SavingsViewWidgetRequest.from_dict(data)

                return savings_view_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SavingsViewWidgetRequest | Unset, data)

        savings_view = _parse_savings_view(d.pop("savingsView", UNSET))

        def _parse_text(data: object) -> None | TextWidgetRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                text_type_0 = TextWidgetRequest.from_dict(data)

                return text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TextWidgetRequest | Unset, data)

        text = _parse_text(d.pop("text", UNSET))

        create_dashboard_widget_request = cls(
            title=title,
            position=position,
            cost_report=cost_report,
            budget=budget,
            savings_view=savings_view,
            text=text,
        )

        return create_dashboard_widget_request
