from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.segment_split_method import SegmentSplitMethod
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_split_join_key_request import SegmentSplitJoinKeyRequest
    from ..models.segment_split_target_request import SegmentSplitTargetRequest


T = TypeVar("T", bound="SegmentSplitRequest")


@_attrs_define
class SegmentSplitRequest:
    """
    Attributes:
        method (SegmentSplitMethod | str | Unset): How the pool is split: by each direct segment's positive cost in the
            calendar month (`proportional`), in equal shares (`even`), by fixed percentages (`percent`) or by a business
            metric's usage each day (`businessMetric`). A workspace holds at most 3 business metric splits. Left out, it is
            `proportional`.
        targets (list[SegmentSplitTargetRequest] | Unset): The direct segments that receive a share, in order, the last
            one taking the rounding remainder. An even split needs two or more, a percent or business metric split one or
            more, and a proportional split takes none. At most 100.
        business_metric_id (None | str | Unset): The business metric a business metric split goes by, one of the same
            workspace. Required for a business metric split, refused for any other.
        label_column (None | str | Unset): The metric's label column whose values decide which target the usage belongs
            to. A label goes to the first target whose name, `matchValues` or `matchPattern` take it. Spaces around it are
            removed. Required for a business metric split, refused for any other.
        label_pattern (None | str | Unset): A regular expression in RE2 syntax a business metric split reads each label
            through before it looks for a target. Its one capture group is the value, or the whole match without one, and a
            label it does not match goes to no target. Left out, each label is read whole. Refused for any other split. At
            most 500 characters.
        join_keys (list[SegmentSplitJoinKeyRequest] | None | Unset): The cost fields a business metric split matches
            usage to cost by. A cost line is then shared only by the usage whose labels hold its values of those fields.
            Left out, every line is shared by the whole day's usage. Refused for any other split. At most 3.
        is_measured_usage_only (bool | Unset): Whether a business metric split divides only the usage the metric
            counted, by the metric's own unit. The rest of the pool's quantity in that unit stays undistributed. Left out,
            it is `false`, which divides the whole pool. `true` is refused for any other split.
    """

    method: SegmentSplitMethod | str | Unset = UNSET
    targets: list[SegmentSplitTargetRequest] | Unset = UNSET
    business_metric_id: None | str | Unset = UNSET
    label_column: None | str | Unset = UNSET
    label_pattern: None | str | Unset = UNSET
    join_keys: list[SegmentSplitJoinKeyRequest] | None | Unset = UNSET
    is_measured_usage_only: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        method = self.method

        targets: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = sent_object("targets_item_data", targets_item_data)

                targets.append(targets_item)

        business_metric_id: None | str | Unset
        if isinstance(self.business_metric_id, Unset):
            business_metric_id = UNSET
        else:
            business_metric_id = self.business_metric_id

        label_column: None | str | Unset
        if isinstance(self.label_column, Unset):
            label_column = UNSET
        else:
            label_column = self.label_column

        label_pattern: None | str | Unset
        if isinstance(self.label_pattern, Unset):
            label_pattern = UNSET
        else:
            label_pattern = self.label_pattern

        join_keys: list[dict[str, Any]] | None | Unset
        if isinstance(self.join_keys, Unset):
            join_keys = UNSET
        elif isinstance(self.join_keys, list):
            join_keys = []
            for join_keys_type_0_item_data in self.join_keys:
                join_keys_type_0_item = sent_object(
                    "join_keys_type_0_item_data", join_keys_type_0_item_data
                )

                join_keys.append(join_keys_type_0_item)

        else:
            join_keys = self.join_keys

        is_measured_usage_only = self.is_measured_usage_only

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if method is not UNSET:
            field_dict["method"] = method
        if targets is not UNSET:
            field_dict["targets"] = targets
        if business_metric_id is not UNSET:
            field_dict["businessMetricId"] = business_metric_id
        if label_column is not UNSET:
            field_dict["labelColumn"] = label_column
        if label_pattern is not UNSET:
            field_dict["labelPattern"] = label_pattern
        if join_keys is not UNSET:
            field_dict["joinKeys"] = join_keys
        if is_measured_usage_only is not UNSET:
            field_dict["isMeasuredUsageOnly"] = is_measured_usage_only

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_join_key_request import SegmentSplitJoinKeyRequest
        from ..models.segment_split_target_request import SegmentSplitTargetRequest

        d = dict(src_dict)
        method = d.pop("method", UNSET)

        _targets = d.pop("targets", UNSET)
        targets: list[SegmentSplitTargetRequest] | Unset = UNSET
        if _targets is not UNSET:
            targets = []
            for targets_item_data in _targets:
                targets_item = SegmentSplitTargetRequest.from_dict(targets_item_data)

                targets.append(targets_item)

        def _parse_business_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        business_metric_id = _parse_business_metric_id(d.pop("businessMetricId", UNSET))

        def _parse_label_column(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_column = _parse_label_column(d.pop("labelColumn", UNSET))

        def _parse_label_pattern(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_pattern = _parse_label_pattern(d.pop("labelPattern", UNSET))

        def _parse_join_keys(
            data: object,
        ) -> list[SegmentSplitJoinKeyRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                join_keys_type_0 = []
                _join_keys_type_0 = data
                for join_keys_type_0_item_data in _join_keys_type_0:
                    join_keys_type_0_item = SegmentSplitJoinKeyRequest.from_dict(
                        join_keys_type_0_item_data
                    )

                    join_keys_type_0.append(join_keys_type_0_item)

                return join_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SegmentSplitJoinKeyRequest] | None | Unset, data)

        join_keys = _parse_join_keys(d.pop("joinKeys", UNSET))

        is_measured_usage_only = d.pop("isMeasuredUsageOnly", UNSET)

        segment_split_request = cls(
            method=method,
            targets=targets,
            business_metric_id=business_metric_id,
            label_column=label_column,
            label_pattern=label_pattern,
            join_keys=join_keys,
            is_measured_usage_only=is_measured_usage_only,
        )

        return segment_split_request
