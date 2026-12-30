from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition_request import UnitCostLabelConditionRequest


T = TypeVar("T", bound="CostAlertUnitCostRequest")


@_attrs_define
class CostAlertUnitCostRequest:
    """
    Attributes:
        business_metric_id (str): The business metric. For `unitCost` the cost is divided by it, for `grossMargin` it is
            the revenue.
        label_filter (list[UnitCostLabelConditionRequest] | None | Unset): Which of the business metric's values count:
            those whose label is one of the values listed for every key. Spaces around keys and values are dropped. Left out
            or null, all of them do. From 1 to 5 keys.
        scale (int | None | Unset): How many units the cost is for: 1, 100, 1000, 1000000 or 1000000000. Left out, it is
            `1`.
    """

    business_metric_id: str
    label_filter: list[UnitCostLabelConditionRequest] | None | Unset = UNSET
    scale: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        business_metric_id = self.business_metric_id

        label_filter: list[dict[str, Any]] | None | Unset
        if isinstance(self.label_filter, Unset):
            label_filter = UNSET
        elif isinstance(self.label_filter, list):
            label_filter = []
            for label_filter_type_0_item_data in self.label_filter:
                label_filter_type_0_item = sent_object(
                    "label_filter_type_0_item_data", label_filter_type_0_item_data
                )

                label_filter.append(label_filter_type_0_item)

        else:
            label_filter = self.label_filter

        scale: int | None | Unset
        if isinstance(self.scale, Unset):
            scale = UNSET
        else:
            scale = self.scale

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "businessMetricId": business_metric_id,
            }
        )
        if label_filter is not UNSET:
            field_dict["labelFilter"] = label_filter
        if scale is not UNSET:
            field_dict["scale"] = scale

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unit_cost_label_condition_request import (
            UnitCostLabelConditionRequest,
        )

        d = dict(src_dict)
        business_metric_id = d.pop("businessMetricId")

        def _parse_label_filter(
            data: object,
        ) -> list[UnitCostLabelConditionRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_filter_type_0 = []
                _label_filter_type_0 = data
                for label_filter_type_0_item_data in _label_filter_type_0:
                    label_filter_type_0_item = UnitCostLabelConditionRequest.from_dict(
                        label_filter_type_0_item_data
                    )

                    label_filter_type_0.append(label_filter_type_0_item)

                return label_filter_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UnitCostLabelConditionRequest] | None | Unset, data)

        label_filter = _parse_label_filter(d.pop("labelFilter", UNSET))

        def _parse_scale(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scale = _parse_scale(d.pop("scale", UNSET))

        cost_alert_unit_cost_request = cls(
            business_metric_id=business_metric_id,
            label_filter=label_filter,
            scale=scale,
        )

        return cost_alert_unit_cost_request
