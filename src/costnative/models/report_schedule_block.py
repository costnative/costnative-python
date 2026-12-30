from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout
from ..models.report_schedule_block_type import ReportScheduleBlockType

if TYPE_CHECKING:
    from ..models.report_grouping import ReportGrouping


T = TypeVar("T", bound="ReportScheduleBlock")


@_attrs_define
class ReportScheduleBlock:
    """
    Attributes:
        type_ (ReportScheduleBlockType | str): What the section holds: the `summary`, the `topGroups`, the `changes`,
            the `alerts` that fired, your own `text`, a `divider` or `savings`.
        limit (int | None): How many groups a `topGroups` or `changes` section lists. Null for every other section.
        group_by (list[ReportGrouping]): The dimensions a `changes` section is broken down by, one level each, in order.
            Empty for every other section.
        min_amount (None | str): The smallest change a `changes` section shows, up or down, in the report's currency.
            Null for every other section.
        min_percent (float | None): The smallest change a `changes` section shows, up or down, in percent of the cost
            before. Null for every other section.
        direction (ChangeDirection | str | None): Which changes a `changes` section shows: `both`, `increases` or
            `decreases`. Null for every other section.
        layout (ChangeLayout | str | None): How a `changes` section is laid out: a `tree`, or a `table` of the deepest
            level with its full path. Null for every other section.
        text (None | str): The plain text of a `text` section. Null for every other section.
        savings_view_id (None | str): The savings view a `savings` section lists. Null for every other section, and once
            the view is deleted.
    """

    type_: ReportScheduleBlockType | str
    limit: int | None
    group_by: list[ReportGrouping]
    min_amount: None | str
    min_percent: float | None
    direction: ChangeDirection | str | None
    layout: ChangeLayout | str | None
    text: None | str
    savings_view_id: None | str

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

        text: None | str
        text = self.text

        savings_view_id: None | str
        savings_view_id = self.savings_view_id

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
                "text": text,
                "savingsViewId": savings_view_id,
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

        def _parse_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        text = _parse_text(d.pop("text"))

        def _parse_savings_view_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        savings_view_id = _parse_savings_view_id(d.pop("savingsViewId"))

        report_schedule_block = cls(
            type_=type_,
            limit=limit,
            group_by=group_by,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
            text=text,
            savings_view_id=savings_view_id,
        )

        return report_schedule_block
