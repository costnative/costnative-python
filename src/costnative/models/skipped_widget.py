from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.widget_skip_reason import WidgetSkipReason
from ..models.widget_type import WidgetType

T = TypeVar("T", bound="SkippedWidget")


@_attrs_define
class SkippedWidget:
    """
    Attributes:
        type_ (WidgetType | str): What the widget showed: `costReport`, `budget` or `savingsView`. A `text` widget is
            never left out.
        title (None | str): The widget's title. Null for a `savingsView` when the token may not read savings findings.
        reason (WidgetSkipReason | str): Why it was left out: `sourceDeleted`, the cost report, budget or savings view
            it showed was deleted.
    """

    type_: WidgetType | str
    title: None | str
    reason: WidgetSkipReason | str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title: None | str
        title = self.title

        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "title": title,
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        reason = d.pop("reason")

        skipped_widget = cls(
            type_=type_,
            title=title,
            reason=reason,
        )

        return skipped_widget
