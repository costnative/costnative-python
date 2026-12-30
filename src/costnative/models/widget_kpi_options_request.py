from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.kpi_figure import KpiFigure
from ..types import UNSET, Unset

T = TypeVar("T", bound="WidgetKpiOptionsRequest")


@_attrs_define
class WidgetKpiOptionsRequest:
    """
    Attributes:
        figure (KpiFigure | str | None | Unset): The figure shown: `total`, `average` for each bin, the report's
            `formula` or `unitCost`, a `calculation`, or `forecast`, where the cost will land at the end of the current
            month whatever the window. Left out, it is `total`.
        calculation_id (None | str | Unset): The workspace's calculation the widget shows. Required with `calculation`
            and refused with every other figure.
    """

    figure: KpiFigure | str | None | Unset = UNSET
    calculation_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        figure: None | str | Unset
        if isinstance(self.figure, Unset):
            figure = UNSET
        else:
            figure = self.figure

        calculation_id: None | str | Unset
        if isinstance(self.calculation_id, Unset):
            calculation_id = UNSET
        else:
            calculation_id = self.calculation_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if figure is not UNSET:
            field_dict["figure"] = figure
        if calculation_id is not UNSET:
            field_dict["calculationId"] = calculation_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_figure(data: object) -> KpiFigure | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(KpiFigure | str | None | Unset, data)

        figure = _parse_figure(d.pop("figure", UNSET))

        def _parse_calculation_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        calculation_id = _parse_calculation_id(d.pop("calculationId", UNSET))

        widget_kpi_options_request = cls(
            figure=figure,
            calculation_id=calculation_id,
        )

        return widget_kpi_options_request
