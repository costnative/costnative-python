from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWidgetChartOptionsRequest")


@_attrs_define
class UpdateWidgetChartOptionsRequest:
    """
    Attributes:
        show_legend (bool | None | Unset): Whether the chart shows its legend. Null shows it. Left out, it stays as it
            is.
        limit (int | None | Unset): How many groups the chart draws, with the others added together as one. Null takes
            `8`. Left out, it stays as it is. From 1 to 8.
    """

    show_legend: bool | None | Unset = UNSET
    limit: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        show_legend: bool | None | Unset
        if isinstance(self.show_legend, Unset):
            show_legend = UNSET
        else:
            show_legend = self.show_legend

        limit: int | None | Unset
        if isinstance(self.limit, Unset):
            limit = UNSET
        else:
            limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if show_legend is not UNSET:
            field_dict["showLegend"] = show_legend
        if limit is not UNSET:
            field_dict["limit"] = limit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_show_legend(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        show_legend = _parse_show_legend(d.pop("showLegend", UNSET))

        def _parse_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        limit = _parse_limit(d.pop("limit", UNSET))

        update_widget_chart_options_request = cls(
            show_legend=show_legend,
            limit=limit,
        )

        return update_widget_chart_options_request
