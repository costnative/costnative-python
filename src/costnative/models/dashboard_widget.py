from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_object
from ..models.widget_type import WidgetType
from ..models.widget_unavailable_reason import WidgetUnavailableReason

if TYPE_CHECKING:
    from ..models.budget_widget import BudgetWidget
    from ..models.cost_report_widget import CostReportWidget
    from ..models.savings_view_widget import SavingsViewWidget
    from ..models.text_widget import TextWidget
    from ..models.widget_position import WidgetPosition


T = TypeVar("T", bound="DashboardWidget")


@_attrs_define
class DashboardWidget:
    """
    Attributes:
        id (str): The widget's ID.
        workspace_id (str): The workspace the widget's dashboard is in.
        dashboard_id (str): The dashboard the widget is on.
        type_ (WidgetType | str): What the widget shows: a `costReport`, a `text`, a `budget` or a `savingsView`.
        unavailable_reason (None | WidgetUnavailableReason | str): Why the widget shows nothing: `sourceDeleted`, its
            cost report, budget or savings view was deleted, or `notShared`, its cost report is not shared with you or the
            token may not view savings (`viewSavingsFindings`). Null when the widget shows what it names.
        title (None | str): The widget's title. Null when what it shows is not shared with you.
        position (WidgetPosition): Where the widget sits on the dashboard's grid.
        cost_report (CostReportWidget | None): What a `costReport` widget shows. Null for every other type, and when the
            cost report is not shared with you.
        budget (BudgetWidget | None): What a `budget` widget shows. Null for every other type.
        savings_view (None | SavingsViewWidget): What a `savingsView` widget shows. Null for every other type, and when
            the token may not view savings (`viewSavingsFindings`).
        text (None | TextWidget): What a `text` widget shows. Null for every other type.
    """

    id: str
    workspace_id: str
    dashboard_id: str
    type_: WidgetType | str
    unavailable_reason: None | WidgetUnavailableReason | str
    title: None | str
    position: WidgetPosition
    cost_report: CostReportWidget | None
    budget: BudgetWidget | None
    savings_view: None | SavingsViewWidget
    text: None | TextWidget

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.budget_widget import BudgetWidget
        from ..models.cost_report_widget import CostReportWidget
        from ..models.savings_view_widget import SavingsViewWidget
        from ..models.text_widget import TextWidget

        id = self.id

        workspace_id = self.workspace_id

        dashboard_id = self.dashboard_id

        type_ = self.type_

        unavailable_reason: None | str
        unavailable_reason = self.unavailable_reason

        title: None | str
        title = self.title

        position = sent_object("position", self.position)

        cost_report: dict[str, Any] | None
        if isinstance(self.cost_report, (CostReportWidget, Mapping)):
            cost_report = sent_object("cost_report", self.cost_report)

        else:
            cost_report = self.cost_report

        budget: dict[str, Any] | None
        if isinstance(self.budget, (BudgetWidget, Mapping)):
            budget = sent_object("budget", self.budget)

        else:
            budget = self.budget

        savings_view: dict[str, Any] | None
        if isinstance(self.savings_view, (SavingsViewWidget, Mapping)):
            savings_view = sent_object("savings_view", self.savings_view)

        else:
            savings_view = self.savings_view

        text: dict[str, Any] | None
        if isinstance(self.text, (TextWidget, Mapping)):
            text = sent_object("text", self.text)

        else:
            text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "dashboardId": dashboard_id,
                "type": type_,
                "unavailableReason": unavailable_reason,
                "title": title,
                "position": position,
                "costReport": cost_report,
                "budget": budget,
                "savingsView": savings_view,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_widget import BudgetWidget
        from ..models.cost_report_widget import CostReportWidget
        from ..models.savings_view_widget import SavingsViewWidget
        from ..models.text_widget import TextWidget
        from ..models.widget_position import WidgetPosition

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        dashboard_id = d.pop("dashboardId")

        type_ = d.pop("type")

        def _parse_unavailable_reason(
            data: object,
        ) -> None | WidgetUnavailableReason | str:
            if data is None:
                return data
            return cast(None | WidgetUnavailableReason | str, data)

        unavailable_reason = _parse_unavailable_reason(d.pop("unavailableReason"))

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        position = WidgetPosition.from_dict(d.pop("position"))

        def _parse_cost_report(data: object) -> CostReportWidget | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                cost_report_type_0 = CostReportWidget.from_dict(data)

                return cost_report_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostReportWidget | None, data)

        cost_report = _parse_cost_report(d.pop("costReport"))

        def _parse_budget(data: object) -> BudgetWidget | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                budget_type_0 = BudgetWidget.from_dict(data)

                return budget_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(BudgetWidget | None, data)

        budget = _parse_budget(d.pop("budget"))

        def _parse_savings_view(data: object) -> None | SavingsViewWidget:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                savings_view_type_0 = SavingsViewWidget.from_dict(data)

                return savings_view_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SavingsViewWidget, data)

        savings_view = _parse_savings_view(d.pop("savingsView"))

        def _parse_text(data: object) -> None | TextWidget:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                text_type_0 = TextWidget.from_dict(data)

                return text_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TextWidget, data)

        text = _parse_text(d.pop("text"))

        dashboard_widget = cls(
            id=id,
            workspace_id=workspace_id,
            dashboard_id=dashboard_id,
            type_=type_,
            unavailable_reason=unavailable_reason,
            title=title,
            position=position,
            cost_report=cost_report,
            budget=budget,
            savings_view=savings_view,
            text=text,
        )

        return dashboard_widget
