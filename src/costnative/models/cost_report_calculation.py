from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostReportCalculation")


@_attrs_define
class CostReportCalculation:
    """
    Attributes:
        calculation_id (str): The calculation's ID.
        is_on_chart (bool): Whether the calculation is drawn as a line on the chart's right axis.
    """

    calculation_id: str
    is_on_chart: bool

    def to_dict(self) -> dict[str, Any]:
        calculation_id = self.calculation_id

        is_on_chart = self.is_on_chart

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calculationId": calculation_id,
                "isOnChart": is_on_chart,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        calculation_id = d.pop("calculationId")

        is_on_chart = d.pop("isOnChart")

        cost_report_calculation = cls(
            calculation_id=calculation_id,
            is_on_chart=is_on_chart,
        )

        return cost_report_calculation
