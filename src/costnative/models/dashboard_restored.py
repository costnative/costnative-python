from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.dashboard import Dashboard
    from ..models.skipped_widget import SkippedWidget


T = TypeVar("T", bound="DashboardRestored")


@_attrs_define
class DashboardRestored:
    """
    Attributes:
        dashboard (Dashboard): The dashboard after the restore.
        skipped_widgets (list[SkippedWidget]): The version's widgets left out, in the version's order. Empty when all of
            them came back.
    """

    dashboard: Dashboard
    skipped_widgets: list[SkippedWidget]

    def to_dict(self) -> dict[str, Any]:
        dashboard = sent_object("dashboard", self.dashboard)

        skipped_widgets = []
        for skipped_widgets_item_data in self.skipped_widgets:
            skipped_widgets_item = sent_object(
                "skipped_widgets_item_data", skipped_widgets_item_data
            )

            skipped_widgets.append(skipped_widgets_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dashboard": dashboard,
                "skippedWidgets": skipped_widgets,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.dashboard import Dashboard
        from ..models.skipped_widget import SkippedWidget

        d = dict(src_dict)
        dashboard = Dashboard.from_dict(d.pop("dashboard"))

        skipped_widgets = []
        _skipped_widgets = d.pop("skippedWidgets")
        for skipped_widgets_item_data in _skipped_widgets:
            skipped_widgets_item = SkippedWidget.from_dict(skipped_widgets_item_data)

            skipped_widgets.append(skipped_widgets_item)

        dashboard_restored = cls(
            dashboard=dashboard,
            skipped_widgets=skipped_widgets,
        )

        return dashboard_restored
