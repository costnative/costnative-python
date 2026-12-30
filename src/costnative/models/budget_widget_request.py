from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.widget_display import WidgetDisplay
from ..types import UNSET, Unset

T = TypeVar("T", bound="BudgetWidgetRequest")


@_attrs_define
class BudgetWidgetRequest:
    """
    Attributes:
        budget_id (str): The budget the widget shows.
        display (None | Unset | WidgetDisplay | str): How the widget is drawn: `kpi`, or `table` with a row for each
            line of a budget that has lines. `chart` and `changes` are refused. Left out, it is `kpi`.
    """

    budget_id: str
    display: None | Unset | WidgetDisplay | str = UNSET

    def to_dict(self) -> dict[str, Any]:
        budget_id = self.budget_id

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budgetId": budget_id,
            }
        )
        if display is not UNSET:
            field_dict["display"] = display

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        budget_id = d.pop("budgetId")

        def _parse_display(data: object) -> None | Unset | WidgetDisplay | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WidgetDisplay | str, data)

        display = _parse_display(d.pop("display", UNSET))

        budget_widget_request = cls(
            budget_id=budget_id,
            display=display,
        )

        return budget_widget_request
