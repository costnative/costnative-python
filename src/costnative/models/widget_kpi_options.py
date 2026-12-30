from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.kpi_figure import KpiFigure

T = TypeVar("T", bound="WidgetKpiOptions")


@_attrs_define
class WidgetKpiOptions:
    """
    Attributes:
        figure (KpiFigure | str | None): The figure shown: `total`, `average` for each bin, the report's `formula` or
            `unitCost`, a `calculation`, or `forecast`, where the cost will land at the end of the current month whatever
            the window. Null reads as `total`.
        calculation_id (None | str): The workspace's calculation the widget shows. Null for every figure but
            `calculation`.
    """

    figure: KpiFigure | str | None
    calculation_id: None | str

    def to_dict(self) -> dict[str, Any]:
        figure: None | str
        figure = self.figure

        calculation_id: None | str
        calculation_id = self.calculation_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "figure": figure,
                "calculationId": calculation_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_figure(data: object) -> KpiFigure | str | None:
            if data is None:
                return data
            return cast(KpiFigure | str | None, data)

        figure = _parse_figure(d.pop("figure"))

        def _parse_calculation_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        calculation_id = _parse_calculation_id(d.pop("calculationId"))

        widget_kpi_options = cls(
            figure=figure,
            calculation_id=calculation_id,
        )

        return widget_kpi_options
