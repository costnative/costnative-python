from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.widget_display import WidgetDisplay
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.widget_options_request import WidgetOptionsRequest


T = TypeVar("T", bound="CostReportWidgetRequest")


@_attrs_define
class CostReportWidgetRequest:
    """
    Attributes:
        cost_report_id (str): The cost report the widget shows.
        display (None | Unset | WidgetDisplay | str): How the widget is drawn: `chart`, `table`, `kpi` or `changes`.
            Left out, it is `chart`.
        options (None | Unset | WidgetOptionsRequest): The widget's settings. Left out, it follows its report and the
            dashboard.
    """

    cost_report_id: str
    display: None | Unset | WidgetDisplay | str = UNSET
    options: None | Unset | WidgetOptionsRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.widget_options_request import WidgetOptionsRequest

        cost_report_id = self.cost_report_id

        display: None | str | Unset
        if isinstance(self.display, Unset):
            display = UNSET
        else:
            display = self.display

        options: dict[str, Any] | None | Unset
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, (WidgetOptionsRequest, Mapping)):
            options = sent_object("options", self.options)

        else:
            options = self.options

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costReportId": cost_report_id,
            }
        )
        if display is not UNSET:
            field_dict["display"] = display
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.widget_options_request import WidgetOptionsRequest

        d = dict(src_dict)
        cost_report_id = d.pop("costReportId")

        def _parse_display(data: object) -> None | Unset | WidgetDisplay | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WidgetDisplay | str, data)

        display = _parse_display(d.pop("display", UNSET))

        def _parse_options(data: object) -> None | Unset | WidgetOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                options_type_0 = WidgetOptionsRequest.from_dict(data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WidgetOptionsRequest, data)

        options = _parse_options(d.pop("options", UNSET))

        cost_report_widget_request = cls(
            cost_report_id=cost_report_id,
            display=display,
            options=options,
        )

        return cost_report_widget_request
