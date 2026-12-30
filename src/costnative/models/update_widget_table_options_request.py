from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.sort_direction import SortDirection
from ..models.widget_table_sort import WidgetTableSort
from ..models.widget_table_view import WidgetTableView
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWidgetTableOptionsRequest")


@_attrs_define
class UpdateWidgetTableOptionsRequest:
    """
    Attributes:
        view (None | Unset | WidgetTableView | str): The table's layout: `group` lists each group beside the period
            before, `period` has one column for each bin, and `rows` lists the cost by date. Null takes `group`. Left out,
            it stays as it is.
        sort (None | Unset | WidgetTableSort | str): What the groups are ordered by: `cost`, `change`, `changePercent`
            or `name`. Null takes `cost`. Left out, it stays as it is.
        sort_direction (None | SortDirection | str | Unset): The order: `ascending` or `descending`. Null takes
            `descending`. Left out, it stays as it is.
        hide_empty_rows (bool | None | Unset): Whether groups that cost nothing are left out. Null lists them. Left out,
            it stays as it is.
        limit (int | None | Unset): How many groups the table lists, with the others added together as one for each
            currency. Null lists them all. Left out, it stays as it is. From 1 to 100.
        decimals (int | None | Unset): How many decimal places an amount shows. Null shows as many as its currency has.
            Left out, it stays as it is. From 0 to 4.
        show_previous_cost (bool | None | Unset): Whether the table shows the cost of the period before. Null hides it.
            Left out, it stays as it is.
        show_change (bool | None | Unset): Whether the table shows the change from the period before. Null hides it.
            Left out, it stays as it is.
        show_change_percent (bool | None | Unset): Whether the table shows the change from the period before in percent.
            Null hides it. Left out, it stays as it is.
    """

    view: None | Unset | WidgetTableView | str = UNSET
    sort: None | Unset | WidgetTableSort | str = UNSET
    sort_direction: None | SortDirection | str | Unset = UNSET
    hide_empty_rows: bool | None | Unset = UNSET
    limit: int | None | Unset = UNSET
    decimals: int | None | Unset = UNSET
    show_previous_cost: bool | None | Unset = UNSET
    show_change: bool | None | Unset = UNSET
    show_change_percent: bool | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        view: None | str | Unset
        if isinstance(self.view, Unset):
            view = UNSET
        else:
            view = self.view

        sort: None | str | Unset
        if isinstance(self.sort, Unset):
            sort = UNSET
        else:
            sort = self.sort

        sort_direction: None | str | Unset
        if isinstance(self.sort_direction, Unset):
            sort_direction = UNSET
        else:
            sort_direction = self.sort_direction

        hide_empty_rows: bool | None | Unset
        if isinstance(self.hide_empty_rows, Unset):
            hide_empty_rows = UNSET
        else:
            hide_empty_rows = self.hide_empty_rows

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        decimals: int | None | Unset
        if isinstance(self.decimals, Unset):
            decimals = UNSET
        else:
            decimals = self.decimals

        show_previous_cost: bool | None | Unset
        if isinstance(self.show_previous_cost, Unset):
            show_previous_cost = UNSET
        else:
            show_previous_cost = self.show_previous_cost

        show_change: bool | None | Unset
        if isinstance(self.show_change, Unset):
            show_change = UNSET
        else:
            show_change = self.show_change

        show_change_percent: bool | None | Unset
        if isinstance(self.show_change_percent, Unset):
            show_change_percent = UNSET
        else:
            show_change_percent = self.show_change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if view is not UNSET:
            field_dict["view"] = view
        if sort is not UNSET:
            field_dict["sort"] = sort
        if sort_direction is not UNSET:
            field_dict["sortDirection"] = sort_direction
        if hide_empty_rows is not UNSET:
            field_dict["hideEmptyRows"] = hide_empty_rows
        if limit is not UNSET:
            field_dict["limit"] = limit
        if decimals is not UNSET:
            field_dict["decimals"] = decimals
        if show_previous_cost is not UNSET:
            field_dict["showPreviousCost"] = show_previous_cost
        if show_change is not UNSET:
            field_dict["showChange"] = show_change
        if show_change_percent is not UNSET:
            field_dict["showChangePercent"] = show_change_percent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_view(data: object) -> None | Unset | WidgetTableView | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WidgetTableView | str, data)

        view = _parse_view(d.pop("view", UNSET))

        def _parse_sort(data: object) -> None | Unset | WidgetTableSort | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WidgetTableSort | str, data)

        sort = _parse_sort(d.pop("sort", UNSET))

        def _parse_sort_direction(data: object) -> None | SortDirection | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | SortDirection | str | Unset, data)

        sort_direction = _parse_sort_direction(d.pop("sortDirection", UNSET))

        def _parse_hide_empty_rows(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        hide_empty_rows = _parse_hide_empty_rows(d.pop("hideEmptyRows", UNSET))

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        def _parse_decimals(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        decimals = _parse_decimals(d.pop("decimals", UNSET))

        def _parse_show_previous_cost(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_previous_cost = _parse_show_previous_cost(d.pop("showPreviousCost", UNSET))

        def _parse_show_change(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_change = _parse_show_change(d.pop("showChange", UNSET))

        def _parse_show_change_percent(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_change_percent = _parse_show_change_percent(
            d.pop("showChangePercent", UNSET)
        )

        update_widget_table_options_request = cls(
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

        return update_widget_table_options_request
