from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.widget_display import WidgetDisplay

T = TypeVar("T", bound="BudgetWidget")


@_attrs_define
class BudgetWidget:
    """
    Attributes:
        budget_id (None | str): The budget the widget shows. Null once the budget is deleted.
        display (WidgetDisplay | str): How the widget is drawn: `kpi`, or `table` with a row for each line of the
            budget.
    """

    budget_id: None | str
    display: WidgetDisplay | str

    def to_dict(self) -> dict[str, Any]:
        budget_id: None | str
        budget_id = self.budget_id

        display = self.display

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budgetId": budget_id,
                "display": display,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_budget_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        budget_id = _parse_budget_id(d.pop("budgetId"))

        display = d.pop("display")

        budget_widget = cls(
            budget_id=budget_id,
            display=display,
        )

        return budget_widget
