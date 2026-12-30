from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.traced_metric_pool import TracedMetricPool


T = TypeVar("T", bound="TracedAllocation")


@_attrs_define
class TracedAllocation:
    """
    Attributes:
        allocation_rule_id (None | str): The allocation rule that claims the line. Null when none does.
        allocation_rule_name (None | str): The allocation rule's name. Null when none claims the line.
        segment_id (None | str): The segment the line goes to. Null when no rule claims it.
        segment_name (None | str): The name of a direct segment's owner, or of a shared segment. Null when no rule
            claims the line, and when the shared segment has no name.
        is_segment_shared (bool | None): Whether it is a shared segment, whose cost is split across direct segments.
            Null when no rule claims the line.
        metric_pool (None | TracedMetricPool): How the line is shared when its segment splits by a business metric. Null
            for any other segment and when no rule claims the line.
    """

    allocation_rule_id: None | str
    allocation_rule_name: None | str
    segment_id: None | str
    segment_name: None | str
    is_segment_shared: bool | None
    metric_pool: None | TracedMetricPool

    def to_dict(self) -> dict[str, Any]:
        from ..models.traced_metric_pool import TracedMetricPool

        allocation_rule_id: None | str
        allocation_rule_id = self.allocation_rule_id

        allocation_rule_name: None | str
        allocation_rule_name = self.allocation_rule_name

        segment_id: None | str
        segment_id = self.segment_id

        segment_name: None | str
        segment_name = self.segment_name

        is_segment_shared: bool | None
        is_segment_shared = self.is_segment_shared

        metric_pool: dict[str, Any] | None
        if isinstance(self.metric_pool, (TracedMetricPool, Mapping)):
            metric_pool = sent_object("metric_pool", self.metric_pool)

        else:
            metric_pool = self.metric_pool

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "allocationRuleId": allocation_rule_id,
                "allocationRuleName": allocation_rule_name,
                "segmentId": segment_id,
                "segmentName": segment_name,
                "isSegmentShared": is_segment_shared,
                "metricPool": metric_pool,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_metric_pool import TracedMetricPool

        d = dict(src_dict)

        def _parse_allocation_rule_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        allocation_rule_id = _parse_allocation_rule_id(d.pop("allocationRuleId"))

        def _parse_allocation_rule_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        allocation_rule_name = _parse_allocation_rule_name(d.pop("allocationRuleName"))

        def _parse_segment_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_id = _parse_segment_id(d.pop("segmentId"))

        def _parse_segment_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_name = _parse_segment_name(d.pop("segmentName"))

        def _parse_is_segment_shared(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_segment_shared = _parse_is_segment_shared(d.pop("isSegmentShared"))

        def _parse_metric_pool(data: object) -> None | TracedMetricPool:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metric_pool_type_0 = TracedMetricPool.from_dict(data)

                return metric_pool_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TracedMetricPool, data)

        metric_pool = _parse_metric_pool(d.pop("metricPool"))

        traced_allocation = cls(
            allocation_rule_id=allocation_rule_id,
            allocation_rule_name=allocation_rule_name,
            segment_id=segment_id,
            segment_name=segment_name,
            is_segment_shared=is_segment_shared,
            metric_pool=metric_pool,
        )

        return traced_allocation
