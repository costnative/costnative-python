from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.widget_display import WidgetDisplay

T = TypeVar("T", bound="SavingsViewWidget")


@_attrs_define
class SavingsViewWidget:
    """
    Attributes:
        savings_view_id (None | str): The savings view the widget shows. Null once the savings view is deleted.
        display (WidgetDisplay | str): How the widget is drawn: `table` or `kpi`.
    """

    savings_view_id: None | str
    display: WidgetDisplay | str

    def to_dict(self) -> dict[str, Any]:
        savings_view_id: None | str
        savings_view_id = self.savings_view_id

        display = self.display

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "savingsViewId": savings_view_id,
                "display": display,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_savings_view_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        savings_view_id = _parse_savings_view_id(d.pop("savingsViewId"))

        display = d.pop("display")

        savings_view_widget = cls(
            savings_view_id=savings_view_id,
            display=display,
        )

        return savings_view_widget
