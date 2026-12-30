from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.widget_display import WidgetDisplay

if TYPE_CHECKING:
    from ..models.widget_options import WidgetOptions


T = TypeVar("T", bound="CostReportWidget")


@_attrs_define
class CostReportWidget:
    """
    Attributes:
        cost_report_id (None | str): The cost report the widget shows. Null once the report is deleted.
        display (WidgetDisplay | str): How the widget is drawn: `chart`, `table`, `kpi` or `changes`.
        options (WidgetOptions): The widget's settings.
    """

    cost_report_id: None | str
    display: WidgetDisplay | str
    options: WidgetOptions

    def to_dict(self) -> dict[str, Any]:
        cost_report_id: None | str
        cost_report_id = self.cost_report_id

        display = self.display

        options = sent_object("options", self.options)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costReportId": cost_report_id,
                "display": display,
                "options": options,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.widget_options import WidgetOptions

        d = dict(src_dict)

        def _parse_cost_report_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId"))

        display = d.pop("display")

        options = WidgetOptions.from_dict(d.pop("options"))

        cost_report_widget = cls(
            cost_report_id=cost_report_id,
            display=display,
            options=options,
        )

        return cost_report_widget
