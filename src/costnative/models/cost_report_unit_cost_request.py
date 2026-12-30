from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_object
from ..models.unit_cost_method import UnitCostMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.unit_cost_label_condition_request import UnitCostLabelConditionRequest


T = TypeVar("T", bound="CostReportUnitCostRequest")


@_attrs_define
class CostReportUnitCostRequest:
    """
    Attributes:
        business_metric_id (str): The business metric, one of the report's workspace.
        label_filter (list[UnitCostLabelConditionRequest] | None | Unset): Which of the business metric's values count:
            those whose label is one of the values listed for every key. Left out or null, all of them do. From 1 to 5 keys.
        method (None | UnitCostMethod | str | Unset): What the business metric's line shows: `perUnit`, the cost or
            usage for each unit of the metric, `grossMargin`, the metric as revenue less the cost, in percent of the
            revenue, or `metricValue`, the metric itself. `perUnit` is refused when the report measures `count`, and
            `grossMargin` when it measures anything but `cost`. `grossMargin` has no figures unless the metric's unit is the
            currency of the report's cost. Left out, it is `perUnit`.
        scale (int | None | Unset): How many of the metric's units a `perUnit` figure is for: 1, 100, 1000, 1000000 or
            1000000000. At 1000 it is the cost per thousand requests, for example. Any other calculation takes only 1. Left
            out, it is `1`.
        target_min (decimal.Decimal | str | None | Unset): The low end of the target band: a cost or usage per `scale`
            units, or a gross margin in percent. 0 or more for `perUnit`, while `grossMargin` can be below 0. `metricValue`
            takes none. Left out, this end is open.
        target_max (decimal.Decimal | str | None | Unset): The high end of the target band, at least `target_min`. 0 or
            more for `perUnit`, while `grossMargin` can be below 0. `metricValue` takes none. Left out, this end is open.
        name (None | str | Unset): The name the line shows in place of the computed one. Spaces around it are dropped,
            and a blank one is refused. Left out, it shows the computed one. At most 100 characters.
    """

    business_metric_id: str
    label_filter: list[UnitCostLabelConditionRequest] | None | Unset = UNSET
    method: None | UnitCostMethod | str | Unset = UNSET
    scale: int | None | Unset = UNSET
    target_min: decimal.Decimal | str | None | Unset = UNSET
    target_max: decimal.Decimal | str | None | Unset = UNSET
    name: None | str | Unset = UNSET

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

        method: None | str | Unset
        if isinstance(self.method, Unset):
            method = UNSET
        else:
            method = self.method

        scale: int | None | Unset
        if isinstance(self.scale, Unset):
            scale = UNSET
        else:
            scale = self.scale

        target_min: None | str | Unset
        if isinstance(self.target_min, Unset):
            target_min = UNSET
        elif isinstance(self.target_min, (decimal.Decimal, float, int)):
            target_min = sent_decimal("target_min", self.target_min)

        else:
            target_min = self.target_min

        target_max: None | str | Unset
        if isinstance(self.target_max, Unset):
            target_max = UNSET
        elif isinstance(self.target_max, (decimal.Decimal, float, int)):
            target_max = sent_decimal("target_max", self.target_max)

        else:
            target_max = self.target_max

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "businessMetricId": business_metric_id,
            }
        )
        if label_filter is not UNSET:
            field_dict["labelFilter"] = label_filter
        if method is not UNSET:
            field_dict["method"] = method
        if scale is not UNSET:
            field_dict["scale"] = scale
        if target_min is not UNSET:
            field_dict["targetMin"] = target_min
        if target_max is not UNSET:
            field_dict["targetMax"] = target_max
        if name is not UNSET:
            field_dict["name"] = name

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

        def _parse_method(data: object) -> None | UnitCostMethod | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | UnitCostMethod | str | Unset, data)

        method = _parse_method(d.pop("method", UNSET))

        def _parse_scale(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        scale = _parse_scale(d.pop("scale", UNSET))

        def _parse_target_min(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        target_min = _parse_target_min(d.pop("targetMin", UNSET))

        def _parse_target_max(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        target_max = _parse_target_max(d.pop("targetMax", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        cost_report_unit_cost_request = cls(
            business_metric_id=business_metric_id,
            label_filter=label_filter,
            method=method,
            scale=scale,
            target_min=target_min,
            target_max=target_max,
            name=name,
        )

        return cost_report_unit_cost_request
