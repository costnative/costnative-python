from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..models.change_direction import ChangeDirection
from ..models.change_layout import ChangeLayout
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_grouping_request import ReportGroupingRequest


T = TypeVar("T", bound="UpdateWidgetChangesOptionsRequest")


@_attrs_define
class UpdateWidgetChangesOptionsRequest:
    """
    Attributes:
        group_by (list[ReportGroupingRequest] | None | Unset): The dimensions the changes are broken down by, one level
            each, in order, in place of all the widget's levels. Null takes the widget's own grouping, or the service and
            the account where it has none. Left out, it stays as it is. From 1 to 4.
        limit (int | None | Unset): How many items the first level lists for rises, and as many for falls. Null takes
            `10`. Left out, it stays as it is. From 5 to 20.
        min_amount (decimal.Decimal | str | None | Unset): The smallest change shown, up or down, in the report's
            currency. Zero or more. Null removes it. Left out, it stays as it is.
        min_percent (float | None | Unset): The smallest change shown, up or down, in percent of the cost before. Zero
            or more. Null removes it. Left out, it stays as it is.
        direction (ChangeDirection | str | None | Unset): Which changes are shown: `both`, `increases` or `decreases`.
            Null takes `both`. Left out, it stays as it is.
        layout (ChangeLayout | str | None | Unset): How the changes are laid out: a `tree`, or a `table` of the deepest
            level with its full path. Null takes `tree`. Left out, it stays as it is.
    """

    group_by: list[ReportGroupingRequest] | None | Unset = UNSET
    limit: int | None | Unset = UNSET
    min_amount: decimal.Decimal | str | None | Unset = UNSET
    min_percent: float | None | Unset = UNSET
    direction: ChangeDirection | str | None | Unset = UNSET
    layout: ChangeLayout | str | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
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

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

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

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by
        if limit is not UNSET:
            field_dict["limit"] = limit
        if min_amount is not UNSET:
            field_dict["minAmount"] = min_amount
        if min_percent is not UNSET:
            field_dict["minPercent"] = min_percent
        if direction is not UNSET:
            field_dict["direction"] = direction
        if layout is not UNSET:
            field_dict["layout"] = layout

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_grouping_request import ReportGroupingRequest

        d = dict(src_dict)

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

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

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

        update_widget_changes_options_request = cls(
            group_by=group_by,
            limit=limit,
            min_amount=min_amount,
            min_percent=min_percent,
            direction=direction,
            layout=layout,
        )

        return update_widget_changes_options_request
