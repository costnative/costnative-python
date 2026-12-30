from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CostReportCalculationRequest")


@_attrs_define
class CostReportCalculationRequest:
    """
    Attributes:
        calculation_id (str): The calculation's ID.
        is_on_chart (bool | Unset): Whether the calculation is drawn as a line on the chart's right axis. Left out, it
            is `false`. Default: False.
    """

    calculation_id: str
    is_on_chart: bool | Unset = False

    def to_dict(self) -> dict[str, Any]:
        calculation_id = self.calculation_id

        is_on_chart = self.is_on_chart

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calculationId": calculation_id,
            }
        )
        if is_on_chart is not UNSET:
            field_dict["isOnChart"] = is_on_chart

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        calculation_id = d.pop("calculationId")

        is_on_chart = d.pop("isOnChart", UNSET)

        cost_report_calculation_request = cls(
            calculation_id=calculation_id,
            is_on_chart=is_on_chart,
        )

        return cost_report_calculation_request
