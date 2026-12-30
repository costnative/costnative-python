from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.widget_display import WidgetDisplay
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_widget_options_request import UpdateWidgetOptionsRequest


T = TypeVar("T", bound="UpdateCostReportWidgetRequest")


@_attrs_define
class UpdateCostReportWidgetRequest:
    """
    Attributes:
        display (WidgetDisplay | str | Unset): How the widget is drawn: `chart`, `table`, `kpi` or `changes`. Left out,
            it stays as it is.
        options (None | Unset | UpdateWidgetOptionsRequest): The settings to change. One left out stays as it is, down
            to a single field of one. Null removes them all.
    """

    display: WidgetDisplay | str | Unset = UNSET
    options: None | Unset | UpdateWidgetOptionsRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_widget_options_request import UpdateWidgetOptionsRequest

        display = self.display

        options: dict[str, Any] | None | Unset
        if isinstance(self.options, Unset):
            options = UNSET
        elif isinstance(self.options, (UpdateWidgetOptionsRequest, Mapping)):
            options = sent_object("options", self.options)

        else:
            options = self.options

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if display is not UNSET:
            field_dict["display"] = display
        if options is not UNSET:
            field_dict["options"] = options

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.update_widget_options_request import UpdateWidgetOptionsRequest

        d = dict(src_dict)
        display = d.pop("display", UNSET)

        def _parse_options(data: object) -> None | Unset | UpdateWidgetOptionsRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                options_type_0 = UpdateWidgetOptionsRequest.from_dict(data)

                return options_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWidgetOptionsRequest, data)

        options = _parse_options(d.pop("options", UNSET))

        update_cost_report_widget_request = cls(
            display=display,
            options=options,
        )

        return update_cost_report_widget_request
