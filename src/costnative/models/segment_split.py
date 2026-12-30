from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.segment_split_method import SegmentSplitMethod

if TYPE_CHECKING:
    from ..models.segment_split_join_key import SegmentSplitJoinKey
    from ..models.segment_split_target import SegmentSplitTarget


T = TypeVar("T", bound="SegmentSplit")


@_attrs_define
class SegmentSplit:
    """
    Attributes:
        method (SegmentSplitMethod | str): How the pool is split: by each direct segment's positive cost in the calendar
            month (`proportional`), in equal shares (`even`), by fixed percentages (`percent`) or by a business metric's
            usage each day (`businessMetric`).
        targets (list[SegmentSplitTarget]): The direct segments that receive a share, in order, the last one taking the
            rounding remainder. Empty for a proportional split.
        business_metric_id (None | str): The business metric a business metric split goes by. Null for any other split.
        label_column (None | str): The metric's label column whose values decide which target the usage belongs to. Null
            for any other split.
        label_pattern (None | str): A regular expression in RE2 syntax a business metric split reads each label through
            before it looks for a target. Its one capture group is the value, or the whole match without one. Null when each
            label is read whole and for any other split.
        is_measured_usage_only (bool): Whether a business metric split divides only the usage the metric counted, by the
            metric's own unit. The rest of the pool's quantity in that unit stays undistributed. `false` when it divides the
            whole pool and for any other split.
        join_keys (list[SegmentSplitJoinKey]): The cost fields a business metric split matches usage to cost by. A cost
            line is shared only by the usage whose labels hold its values of those fields. Empty when every line is shared
            by the whole day's usage and for any other split.
    """

    method: SegmentSplitMethod | str
    targets: list[SegmentSplitTarget]
    business_metric_id: None | str
    label_column: None | str
    label_pattern: None | str
    is_measured_usage_only: bool
    join_keys: list[SegmentSplitJoinKey]

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        targets = []
        for targets_item_data in self.targets:
            targets_item = sent_object("targets_item_data", targets_item_data)

            targets.append(targets_item)

        business_metric_id: None | str
        business_metric_id = self.business_metric_id

        label_column: None | str
        label_column = self.label_column

        label_pattern: None | str
        label_pattern = self.label_pattern

        is_measured_usage_only = self.is_measured_usage_only

        join_keys = []
        for join_keys_item_data in self.join_keys:
            join_keys_item = sent_object("join_keys_item_data", join_keys_item_data)

            join_keys.append(join_keys_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "method": method,
                "targets": targets,
                "businessMetricId": business_metric_id,
                "labelColumn": label_column,
                "labelPattern": label_pattern,
                "isMeasuredUsageOnly": is_measured_usage_only,
                "joinKeys": join_keys,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_join_key import SegmentSplitJoinKey
        from ..models.segment_split_target import SegmentSplitTarget

        d = dict(src_dict)
        method = d.pop("method")

        targets = []
        _targets = d.pop("targets")
        for targets_item_data in _targets:
            targets_item = SegmentSplitTarget.from_dict(targets_item_data)

            targets.append(targets_item)

        def _parse_business_metric_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        business_metric_id = _parse_business_metric_id(d.pop("businessMetricId"))

        def _parse_label_column(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label_column = _parse_label_column(d.pop("labelColumn"))

        def _parse_label_pattern(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label_pattern = _parse_label_pattern(d.pop("labelPattern"))

        is_measured_usage_only = d.pop("isMeasuredUsageOnly")

        join_keys = []
        _join_keys = d.pop("joinKeys")
        for join_keys_item_data in _join_keys:
            join_keys_item = SegmentSplitJoinKey.from_dict(join_keys_item_data)

            join_keys.append(join_keys_item)

        segment_split = cls(
            method=method,
            targets=targets,
            business_metric_id=business_metric_id,
            label_column=label_column,
            label_pattern=label_pattern,
            is_measured_usage_only=is_measured_usage_only,
            join_keys=join_keys,
        )

        return segment_split
