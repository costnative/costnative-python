from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout

if TYPE_CHECKING:
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="WidgetChangesOptions")


@_attrs_define
class WidgetChangesOptions:
    """
    Attributes:
        group_by (list[ReportGrouping] | None): The dimensions the changes are broken down by, one level each, in order.
            Null when they are the widget's own grouping, or the service and the account where it has none.
        limit (int | None): How many items the first level lists for rises, and as many for falls. Null reads as `10`.
        min_amount (None | str): The smallest change shown, up or down, in the report's currency. Null when every change
            is.
        min_percent (float | None): The smallest change shown, up or down, in percent of the cost before. Null when
            every change is.
        direction (ChangeDirection | str | None): Which changes are shown: `both`, `increases` or `decreases`. Null
            reads as `both`.
        layout (ChangeLayout | str | None): How the changes are laid out: a `tree`, or a `table` of the deepest level
            with its full path. Null reads as `tree`.
    """

    group_by: list[ReportGrouping] | None
    limit: int | None
    min_amount: None | str
    min_percent: float | None
    direction: ChangeDirection | str | None
    layout: ChangeLayout | str | None

    def to_dict(self) -> dict[str, Any]:
        group_by: list[dict[str, Any]] | None
        if isinstance(self.group_by, list):
            group_by = []
            for group_by_type_0_item_data in self.group_by:
                group_by_type_0_item = sent_object(
                    "group_by_type_0_item_data", group_by_type_0_item_data
                )

                group_by.append(group_by_type_0_item)

        else:
            group_by = self.group_by

        limit: int | None
        limit = self.limit

        min_amount: None | str
        min_amount = self.min_amount

        min_percent: float | None
        min_percent = self.min_percent

        direction: None | str
        direction = self.direction

        layout: None | str
        layout = self.layout

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "groupBy": group_by,
                "limit": limit,
                "minAmount": min_amount,
                "minPercent": min_percent,
                "direction": direction,
                "layout": layout,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping import ReportGrouping

        d = dict(src_dict)

        def _parse_group_by(data: object) -> list[ReportGrouping] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = []
                _group_by_type_0 = data
                for group_by_type_0_item_data in _group_by_type_0:
                    group_by_type_0_item = ReportGrouping.from_dict(
                        group_by_type_0_item_data
                    )

                    group_by_type_0.append(group_by_type_0_item)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGrouping] | None, data)

        group_by = _parse_group_by(d.pop("groupBy"))

        def _parse_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit = _parse_limit(d.pop("limit"))

        def _parse_min_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        min_amount = _parse_min_amount(d.pop("minAmount"))

        def _parse_min_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        min_percent = _parse_min_percent(d.pop("minPercent"))

        def _parse_direction(data: object) -> ChangeDirection | str | None:
            if data is None:
                return data
            return cast(ChangeDirection | str | None, data)

        direction = _parse_direction(d.pop("direction"))

        def _parse_layout(data: object) -> ChangeLayout | str | None:
            if data is None:
                return data
            return cast(ChangeLayout | str | None, data)

        layout = _parse_layout(d.pop("layout"))

        widget_changes_options = cls(
            group_by=group_by,
            limit=limit,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
        )

        return widget_changes_options
