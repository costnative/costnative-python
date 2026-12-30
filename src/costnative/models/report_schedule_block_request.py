from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout
from ..models.report_schedule_block_type import ReportScheduleBlockType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="ReportScheduleBlockRequest")


@_attrs_define
class ReportScheduleBlockRequest:
    """
    Attributes:
        type_ (ReportScheduleBlockType | str): What the section holds: the `summary`, the `topGroups`, the `changes`,
            the `alerts` that fired, your own `text`, a `divider` or `savings`.
        limit (int | None | Unset): How many groups a `topGroups` or `changes` section lists. Left out, it is `5` for
            `topGroups` and `10` for `changes`. From 5 to 50.
        group_by (list[ReportGroupingRequest] | None | Unset): The dimensions a `changes` section is broken down by, one
            level each, in order. Required for that section, from 1 to 4. Every other takes none, so leave it out or send an
            empty list.
        min_amount (decimal.Decimal | str | None | Unset): The smallest change a `changes` section shows, up or down, in
            the report's currency. 0 or more. Left out, it is `0`.
        min_percent (float | None | Unset): The smallest change a `changes` section shows, up or down, in percent of the
            cost before. 0 or more. Left out, it is `0`.
        direction (ChangeDirection | str | None | Unset): Which changes a `changes` section shows: `both`, `increases`
            or `decreases`. Left out, it is `both`.
        layout (ChangeLayout | str | None | Unset): How a `changes` section is laid out: a `tree`, or a `table` of the
            deepest level with its full path. Left out, it is `tree`.
        text (None | str | Unset): The plain text of a `text` section, which requires it. Its line breaks are stored as
            `\\n`. It may hold the placeholders {report}, {schedule}, {period}, {total}, {change} and {dataThrough}. At most
            1,000 characters and 20 lines.
        savings_view_id (None | str | Unset): The savings view a `savings` section lists. Required for that section.
    """

    type_: ReportScheduleBlockType | str
    limit: int | None | Unset = UNSET
    group_by: list[ReportGroupingRequest] | None | Unset = UNSET
    min_amount: decimal.Decimal | str | None | Unset = UNSET
    min_percent: float | None | Unset = UNSET
    direction: ChangeDirection | str | None | Unset = UNSET
    layout: ChangeLayout | str | None | Unset = UNSET
    text: None | str | Unset = UNSET
    savings_view_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        group_by: list[dict[str, Any]] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = []
            for group_by_type_0_item_data in self.group_by:
                group_by_type_0_item = sent_object(
                    "group_by_type_0_item_data", group_by_type_0_item_data
                )

                group_by.append(group_by_type_0_item)

        else:
            group_by = self.group_by

        min_amount: None | str | Unset
        if isinstance(self.min_amount, Unset):
            min_amount = UNSET
        elif isinstance(self.min_amount, (decimal.Decimal, float, int)):
            min_amount = sent_decimal("min_amount", self.min_amount)

        else:
            min_amount = self.min_amount

        min_percent: float | None | Unset
        if isinstance(self.min_percent, Unset):
            min_percent = UNSET
        else:
            min_percent = self.min_percent

        direction: None | str | Unset
        if isinstance(self.direction, Unset):
            direction = UNSET
        else:
            direction = self.direction

        layout: None | str | Unset
        if isinstance(self.layout, Unset):
            layout = UNSET
        else:
            layout = self.layout

        text: None | str | Unset
        if isinstance(self.text, Unset):
            text = UNSET
        else:
            text = self.text

        savings_view_id: None | str | Unset
        if isinstance(self.savings_view_id, Unset):
            savings_view_id = UNSET
        else:
            savings_view_id = self.savings_view_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if limit is not UNSET:
            field_dict["limit"] = limit
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if min_percent is not UNSET:
            field_dict["minPercent"] = min_percent
        if direction is not UNSET:
            field_dict["direction"] = direction
        if layout is not UNSET:
            field_dict["layout"] = layout
        if text is not UNSET:
            field_dict["text"] = text
        if savings_view_id is not UNSET:
            field_dict["savingsViewId"] = savings_view_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_group_by(data: object) -> list[ReportGroupingRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = []
                _group_by_type_0 = data
                for group_by_type_0_item_data in _group_by_type_0:
                    group_by_type_0_item = ReportGroupingRequest.from_dict(
                        group_by_type_0_item_data
                    )

                    group_by_type_0.append(group_by_type_0_item)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportGroupingRequest] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        def _parse_min_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        min_amount = _parse_min_amount(d.pop("minAmount", UNSET))

        def _parse_min_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_percent = _parse_min_percent(d.pop("minPercent", UNSET))

        def _parse_direction(data: object) -> ChangeDirection | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ChangeDirection | str | None | Unset, data)

        direction = _parse_direction(d.pop("direction", UNSET))

        def _parse_layout(data: object) -> ChangeLayout | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(ChangeLayout | str | None | Unset, data)

        layout = _parse_layout(d.pop("layout", UNSET))

        def _parse_text(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        text = _parse_text(d.pop("text", UNSET))

        def _parse_savings_view_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        savings_view_id = _parse_savings_view_id(d.pop("savingsViewId", UNSET))

        report_schedule_block_request = cls(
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

        return report_schedule_block_request
