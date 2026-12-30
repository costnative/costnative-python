from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.unit_cost_method import UnitCostMethod

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition import UnitCostLabelCondition


T = TypeVar("T", bound="CostReportUnitCost")


@_attrs_define
class CostReportUnitCost:
    """
    Attributes:
        business_metric_id (str): The business metric's ID.
        label_filter (list[UnitCostLabelCondition] | None): Which of the business metric's values count: those whose
            label is one of the values listed for every key. Null when all of them do.
        method (UnitCostMethod | str): What the business metric's line shows: `perUnit`, the cost or usage for each unit
            of the metric, `grossMargin`, the metric as revenue less the cost, in percent of the revenue, or `metricValue`,
            the metric itself.
        scale (int): How many of the metric's units a `perUnit` figure is for. Any other calculation answers `1`.
        target_min (None | str): The low end of the target band: a cost or usage per `scale` units, or a gross margin in
            percent. Null when this end is open.
        target_max (None | str): The high end of the target band. Null when this end is open.
        name (None | str): The name the line shows in place of the computed one. Null when it shows the computed one.
    """

    business_metric_id: str
    label_filter: list[UnitCostLabelCondition] | None
    method: UnitCostMethod | str
    scale: int
    target_min: None | str
    target_max: None | str
    name: None | str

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

        method = self.method

        scale = self.scale

        target_min: None | str
        target_min = self.target_min

        target_max: None | str
        target_max = self.target_max

        name: None | str
        name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "businessMetricId": business_metric_id,
                "labelFilter": label_filter,
                "method": method,
                "scale": scale,
                "targetMin": target_min,
                "targetMax": target_max,
                "name": name,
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

        method = d.pop("method")

        scale = d.pop("scale")

        def _parse_target_min(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_min = _parse_target_min(d.pop("targetMin"))

        def _parse_target_max(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        target_max = _parse_target_max(d.pop("targetMax"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        cost_report_unit_cost = cls(
            business_metric_id=business_metric_id,
            label_filter=label_filter,
            method=method,
            scale=scale,
            target_min=target_min,
            target_max=target_max,
            name=name,
        )

        return cost_report_unit_cost
