from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.sort_direction import SortDirection
from ..models.widget_table_sort import WidgetTableSort
from ..models.widget_table_view import WidgetTableView

T = TypeVar("T", bound="WidgetTableOptions")


@_attrs_define
class WidgetTableOptions:
    """
    Attributes:
        view (None | WidgetTableView | str): The table's layout: `group` lists each group beside the period before,
            `period` has one column for each bin, and `rows` lists the cost by date. Null reads as `group`.
        sort (None | WidgetTableSort | str): What the groups are ordered by: `cost`, `change`, `changePercent` or
            `name`. Null reads as `cost`.
        sort_direction (None | SortDirection | str): The order: `ascending` or `descending`. Null reads as `descending`.
        hide_empty_rows (bool | None): Whether groups that cost nothing are left out. Null reads as `false`.
        limit (int | None): How many groups the table lists, with the others added together as one for each currency.
            Null when it lists them all.
        decimals (int | None): How many decimal places an amount shows. Null when it shows as many as its currency has.
        show_previous_cost (bool | None): Whether the table shows the cost of the period before. Null reads as `false`.
        show_change (bool | None): Whether the table shows the change from the period before. Null reads as `false`.
        show_change_percent (bool | None): Whether the table shows the change from the period before in percent. Null
            reads as `false`.
    """

    view: None | WidgetTableView | str
    sort: None | WidgetTableSort | str
    sort_direction: None | SortDirection | str
    hide_empty_rows: bool | None
    limit: int | None
    decimals: int | None
    show_previous_cost: bool | None
    show_change: bool | None
    show_change_percent: bool | None

    def to_dict(self) -> dict[str, Any]:
        view: None | str
        view = self.view

        sort: None | str
        sort = self.sort

        sort_direction: None | str
        sort_direction = self.sort_direction

        hide_empty_rows: bool | None
        hide_empty_rows = self.hide_empty_rows

        limit: int | None
        limit = self.limit

        decimals: int | None
        decimals = self.decimals

        show_previous_cost: bool | None
        show_previous_cost = self.show_previous_cost

        show_change: bool | None
        show_change = self.show_change

        show_change_percent: bool | None
        show_change_percent = self.show_change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "view": view,
                "sort": sort,
                "sortDirection": sort_direction,
                "hideEmptyRows": hide_empty_rows,
                "limit": limit,
                "decimals": decimals,
                "showPreviousCost": show_previous_cost,
                "showChange": show_change,
                "showChangePercent": show_change_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_view(data: object) -> None | WidgetTableView | str:
            if data is None:
                return data
            return cast(None | WidgetTableView | str, data)

        view = _parse_view(d.pop("view"))

        def _parse_sort(data: object) -> None | WidgetTableSort | str:
            if data is None:
                return data
            return cast(None | WidgetTableSort | str, data)

        sort = _parse_sort(d.pop("sort"))

        def _parse_sort_direction(data: object) -> None | SortDirection | str:
            if data is None:
                return data
            return cast(None | SortDirection | str, data)

        sort_direction = _parse_sort_direction(d.pop("sortDirection"))

        def _parse_hide_empty_rows(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        hide_empty_rows = _parse_hide_empty_rows(d.pop("hideEmptyRows"))

        def _parse_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit = _parse_limit(d.pop("limit"))

        def _parse_decimals(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        decimals = _parse_decimals(d.pop("decimals"))

        def _parse_show_previous_cost(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        show_previous_cost = _parse_show_previous_cost(d.pop("showPreviousCost"))

        def _parse_show_change(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        show_change = _parse_show_change(d.pop("showChange"))

        def _parse_show_change_percent(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        show_change_percent = _parse_show_change_percent(d.pop("showChangePercent"))

        widget_table_options = cls(
            view=view,
            sort=sort,
            sort_direction=sort_direction,
            hide_empty_rows=hide_empty_rows,
            limit=limit,
            decimals=decimals,
            show_previous_cost=show_previous_cost,
            show_change=show_change,
            show_change_percent=show_change_percent,
        )

        return widget_table_options
