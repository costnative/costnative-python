from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout
from ..models.cost_alert_message_block_type import CostAlertMessageBlockType

if TYPE_CHECKING:
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="CostAlertMessageBlock")


@_attrs_define
class CostAlertMessageBlock:
    """
    Attributes:
        type_ (CostAlertMessageBlockType | str): What the breakdown shows: `topGroups`, the largest groups, or
            `changes`, what changed most.
        limit (int | None): How many groups the breakdown lists: the number sent, or else `5` for `topGroups` and `10`
            for `changes`.
        group_by (list[ReportGrouping]): The dimensions the cost is broken down by, in order, one level each for
            `changes`.
        min_amount (None | str): The smallest change shown, up or down, in the alert's currency. Null for `topGroups`.
        min_percent (float | None): The smallest change shown, up or down, in percent of the cost before. Null for
            `topGroups`.
        direction (ChangeDirection | str | None): Which changes are shown: `both`, `increases` or `decreases`. Null for
            `topGroups`.
        layout (ChangeLayout | str | None): How the changes are laid out: a `tree`, or a `table` of the deepest level
            with its full path. Null for `topGroups`.
    """

    type_: CostAlertMessageBlockType | str
    limit: int | None
    group_by: list[ReportGrouping]
    min_amount: None | str
    min_percent: float | None
    direction: ChangeDirection | str | None
    layout: ChangeLayout | str | None

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        limit: int | None
        limit = self.limit

        group_by = []
        for group_by_item_data in self.group_by:
            group_by_item = sent_object("group_by_item_data", group_by_item_data)

            group_by.append(group_by_item)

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
                "type": type_,
                "limit": limit,
                "groupBy": group_by,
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
        type_ = d.pop("type")

        def _parse_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit = _parse_limit(d.pop("limit"))

        group_by = []
        _group_by = d.pop("groupBy")
        for group_by_item_data in _group_by:
            group_by_item = ReportGrouping.from_dict(group_by_item_data)

            group_by.append(group_by_item)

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

        cost_alert_message_block = cls(
            type_=type_,
            limit=limit,
            group_by=group_by,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
        )

        return cost_alert_message_block
