from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.widget_display import WidgetDisplay
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBudgetWidgetRequest")


@_attrs_define
class UpdateBudgetWidgetRequest:
    """
    Attributes:
        display (WidgetDisplay | str | Unset): How the widget is drawn: `kpi`, or `table` with a row for each line of a
            budget that has lines. `chart` and `changes` are refused. Left out, it stays as it is.
    """

    display: WidgetDisplay | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        display = self.display

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if display is not UNSET:
            field_dict["display"] = display

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        display = d.pop("display", UNSET)

        update_budget_widget_request = cls(
            display=display,
        )

        return update_budget_widget_request
