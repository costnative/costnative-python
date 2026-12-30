from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_budget_widget_request import UpdateBudgetWidgetRequest
    from ..models.update_cost_report_widget_request import UpdateCostReportWidgetRequest
    from ..models.update_savings_view_widget_request import (
        UpdateSavingsViewWidgetRequest,
    )
    from ..models.update_text_widget_request import UpdateTextWidgetRequest
    from ..models.update_widget_position_request import UpdateWidgetPositionRequest


T = TypeVar("T", bound="UpdateDashboardWidgetRequest")


@_attrs_define
class UpdateDashboardWidgetRequest:
    """
    Attributes:
        title (None | str | Unset): The widget's title. Left out, it stays as it is. Null is taken only for a widget
            that answers null, and changes nothing. At most 200 characters.
        position (UpdateWidgetPositionRequest | Unset): Where the widget sits on the dashboard's grid. A part left out
            stays as it is.
        cost_report (None | Unset | UpdateCostReportWidgetRequest): What to change of a `cost_report` widget. Every
            other takes none. Left out or null, it stays as it is.
        budget (None | Unset | UpdateBudgetWidgetRequest): What to change of a `budget` widget. Every other takes none.
            Left out or null, it stays as it is.
        savings_view (None | Unset | UpdateSavingsViewWidgetRequest): What to change of a `savings_view` widget. Every
            other takes none. Left out or null, it stays as it is.
        text (None | Unset | UpdateTextWidgetRequest): What to change of a `text` widget. Every other takes none. Left
            out or null, it stays as it is.
    """

    title: None | str | Unset = UNSET
    position: UpdateWidgetPositionRequest | Unset = UNSET
    cost_report: None | Unset | UpdateCostReportWidgetRequest = UNSET
    budget: None | Unset | UpdateBudgetWidgetRequest = UNSET
    savings_view: None | Unset | UpdateSavingsViewWidgetRequest = UNSET
    text: None | Unset | UpdateTextWidgetRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_budget_widget_request import UpdateBudgetWidgetRequest
        from ..models.update_cost_report_widget_request import (
            UpdateCostReportWidgetRequest,
        )
        from ..models.update_savings_view_widget_request import (
            UpdateSavingsViewWidgetRequest,
        )
        from ..models.update_text_widget_request import UpdateTextWidgetRequest

        title: None | str | Unset
        if isinstance(self.title, Unset):
            title = UNSET
        else:
            title = self.title

        position: dict[str, Any] | Unset = UNSET
        if not isinstance(self.position, Unset):
            position = sent_object("position", self.position)

        cost_report: dict[str, Any] | None | Unset
        if isinstance(self.cost_report, Unset):
            cost_report = UNSET
        elif isinstance(self.cost_report, (UpdateCostReportWidgetRequest, Mapping)):
            cost_report = sent_object("cost_report", self.cost_report)

        else:
            cost_report = self.cost_report

        budget: dict[str, Any] | None | Unset
        if isinstance(self.budget, Unset):
            budget = UNSET
        elif isinstance(self.budget, (UpdateBudgetWidgetRequest, Mapping)):
            budget = sent_object("budget", self.budget)

        else:
            budget = self.budget

        savings_view: dict[str, Any] | None | Unset
        if isinstance(self.savings_view, Unset):
            savings_view = UNSET
        elif isinstance(self.savings_view, (UpdateSavingsViewWidgetRequest, Mapping)):
            savings_view = sent_object("savings_view", self.savings_view)

        else:
            savings_view = self.savings_view

        text: dict[str, Any] | None | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        elif isinstance(self.text, (UpdateTextWidgetRequest, Mapping)):
            text = sent_object("text", self.text)

        else:
            text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if position is not UNSET:
            field_dict["position"] = position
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
        from ..models.update_budget_widget_request import UpdateBudgetWidgetRequest
        from ..models.update_cost_report_widget_request import (
            UpdateCostReportWidgetRequest,
        )
        from ..models.update_savings_view_widget_request import (
            UpdateSavingsViewWidgetRequest,
        )
        from ..models.update_text_widget_request import UpdateTextWidgetRequest
        from ..models.update_widget_position_request import UpdateWidgetPositionRequest

        d = dict(src_dict)

        def _parse_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        title = _parse_title(d.pop("title", UNSET))

        _position = d.pop("position", UNSET)
        position: UpdateWidgetPositionRequest | Unset
        if isinstance(_position, Unset):
            position = UNSET
        else:
            position = UpdateWidgetPositionRequest.from_dict(_position)

        def _parse_cost_report(
            data: object,
        ) -> None | Unset | UpdateCostReportWidgetRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_report_type_0 = UpdateCostReportWidgetRequest.from_dict(data)

                return cost_report_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateCostReportWidgetRequest, data)

        cost_report = _parse_cost_report(d.pop("costReport", UNSET))

        def _parse_budget(data: object) -> None | Unset | UpdateBudgetWidgetRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                budget_type_0 = UpdateBudgetWidgetRequest.from_dict(data)

                return budget_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateBudgetWidgetRequest, data)

        budget = _parse_budget(d.pop("budget", UNSET))

        def _parse_savings_view(
            data: object,
        ) -> None | Unset | UpdateSavingsViewWidgetRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                savings_view_type_0 = UpdateSavingsViewWidgetRequest.from_dict(data)

                return savings_view_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateSavingsViewWidgetRequest, data)

        savings_view = _parse_savings_view(d.pop("savingsView", UNSET))

        def _parse_text(data: object) -> None | Unset | UpdateTextWidgetRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                text_type_0 = UpdateTextWidgetRequest.from_dict(data)

                return text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTextWidgetRequest, data)

        text = _parse_text(d.pop("text", UNSET))

        update_dashboard_widget_request = cls(
            title=title,
            position=position,
            cost_report=cost_report,
            budget=budget,
            savings_view=savings_view,
            text=text,
        )

        return update_dashboard_widget_request
