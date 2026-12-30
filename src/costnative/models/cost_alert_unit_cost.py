from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition import UnitCostLabelCondition


T = TypeVar("T", bound="CostAlertUnitCost")


@_attrs_define
class CostAlertUnitCost:
    """
    Attributes:
        business_metric_id (str): The business metric. For `unitCost` the cost is divided by it, for `grossMargin` it is
            the revenue.
        label_filter (list[UnitCostLabelCondition] | None): Which of the business metric's values count: those whose
            label is one of the values listed for every key. Null when all of them do.
        scale (int): How many units of the business metric the cost is for.
    """

    business_metric_id: str
    label_filter: list[UnitCostLabelCondition] | None
    scale: int

    def to_dict(self) -> dict[str, Any]:
        business_metric_id = self.business_metric_id

        label_filter: list[dict[str, Any]] | None
        if isinstance(self.label_filter, list):
            label_filter = []
            for label_filter_type_0_item_data in self.label_filter:
                label_filter_type_0_item = sent_object(
                    "label_filter_type_0_item_data", label_filter_type_0_item_data
                )

                label_filter.append(label_filter_type_0_item)

        else:
            label_filter = self.label_filter

        scale = self.scale

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "businessMetricId": business_metric_id,
                "labelFilter": label_filter,
                "scale": scale,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition import UnitCostLabelCondition

        d = dict(src_dict)
        business_metric_id = d.pop("businessMetricId")

        def _parse_label_filter(data: object) -> list[UnitCostLabelCondition] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_filter_type_0 = []
                _label_filter_type_0 = data
                for label_filter_type_0_item_data in _label_filter_type_0:
                    label_filter_type_0_item = UnitCostLabelCondition.from_dict(
                        label_filter_type_0_item_data
                    )

                    label_filter_type_0.append(label_filter_type_0_item)

                return label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelCondition] | None, data)

        label_filter = _parse_label_filter(d.pop("labelFilter"))

        scale = d.pop("scale")

        cost_alert_unit_cost = cls(
            business_metric_id=business_metric_id,
            label_filter=label_filter,
            scale=scale,
        )

        return cost_alert_unit_cost
