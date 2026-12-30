from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="WidgetChartOptions")


@_attrs_define
class WidgetChartOptions:
    """
    Attributes:
        show_legend (bool | None): Whether the chart shows its legend. Null reads as `true`.
        limit (int | None): How many groups the chart draws, with the others added together as one. Null reads as `8`.
    """

    show_legend: bool | None
    limit: int | None

    def to_dict(self) -> dict[str, Any]:
        show_legend: bool | None
        show_legend = self.show_legend

        limit: int | None
        limit = self.limit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "showLegend": show_legend,
                "limit": limit,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_show_legend(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        show_legend = _parse_show_legend(d.pop("showLegend"))

        def _parse_limit(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        limit = _parse_limit(d.pop("limit"))

        widget_chart_options = cls(
            show_legend=show_legend,
            limit=limit,
        )

        return widget_chart_options
