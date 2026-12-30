from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.widget_display import WidgetDisplay
from ..types import UNSET, Unset

T = TypeVar("T", bound="SavingsViewWidgetRequest")


@_attrs_define
class SavingsViewWidgetRequest:
    """
    Attributes:
        savings_view_id (str): The savings view the widget shows. It needs the right to view savings
            (`viewSavingsFindings`).
        display (None | Unset | WidgetDisplay | str): How the widget is drawn: `table` or `kpi`. `chart` and `changes`
            are refused. Left out, it is `table`.
    """

    savings_view_id: str
    display: None | Unset | WidgetDisplay | str = UNSET

    def to_dict(self) -> dict[str, Any]:
        savings_view_id = self.savings_view_id

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "savingsViewId": savings_view_id,
            }
        )
        if display is not UNSET:
            field_dict["display"] = display

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        savings_view_id = d.pop("savingsViewId")

        def _parse_display(data: object) -> None | Unset | WidgetDisplay | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WidgetDisplay | str, data)

        display = _parse_display(d.pop("display", UNSET))

        savings_view_widget_request = cls(
            savings_view_id=savings_view_id,
            display=display,
        )

        return savings_view_widget_request
