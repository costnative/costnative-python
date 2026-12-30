from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.cost_alert_measure import CostAlertMeasure

T = TypeVar("T", bound="CostAlertFiringCondition")


@_attrs_define
class CostAlertFiringCondition:
    """
    Attributes:
        measure (CostAlertMeasure | str): What was measured: `cost`, `unitCost`, `grossMargin`, `commitmentCoverage` or
            `usage`.
    """

    measure: CostAlertMeasure | str

    def to_dict(self) -> dict[str, Any]:
        measure = self.measure

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measure": measure,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        measure = d.pop("measure")

        cost_alert_firing_condition = cls(
            measure=measure,
        )

        return cost_alert_firing_condition
