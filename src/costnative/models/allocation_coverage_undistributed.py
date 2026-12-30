from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.allocation_coverage_group import AllocationCoverageGroup


T = TypeVar("T", bound="AllocationCoverageUndistributed")


@_attrs_define
class AllocationCoverageUndistributed:
    """
    Attributes:
        unmapped_labels_cost (str): The cost whose usage has labels no target takes.
        no_usage_cost (str): The cost without usage to share it by, because its group has none on the day or in the 31
            days before it.
        beyond_cap_cost (str): The cost of groups that have usage but are left out, because the split weighs only those
            with the most usage.
        empty_join_value_cost (str): The cost of lines with no value for a cost field the split matches usage by.
        unmeasured_cost (str): The cost whose usage the metric did not count. `0` unless the split divides only the
            usage the metric counted.
        no_usage_groups (list[AllocationCoverageGroup]): The groups with the most cost and no usage the split weighs,
            the largest first. At most 10. A group with `isBeyondCap` has its cost in `beyond_cap_cost`.
        unmeasured_groups (list[AllocationCoverageGroup]): The groups with the most cost whose usage the metric did not
            count, the largest first. At most 10.
        beyond_cap_group_count (int): How many groups have usage but are left out, because the split weighs only those
            with the most usage.
        beyond_cap_usage_percent (float): The percent of the metric's usage the groups left out hold, from 0 to 100, to
            four decimals.
    """

    unmapped_labels_cost: str
    no_usage_cost: str
    beyond_cap_cost: str
    empty_join_value_cost: str
    unmeasured_cost: str
    no_usage_groups: list[AllocationCoverageGroup]
    unmeasured_groups: list[AllocationCoverageGroup]
    beyond_cap_group_count: int
    beyond_cap_usage_percent: float

    def to_dict(self) -> dict[str, Any]:
        unmapped_labels_cost = self.unmapped_labels_cost

        no_usage_cost = self.no_usage_cost

        beyond_cap_cost = self.beyond_cap_cost

        empty_join_value_cost = self.empty_join_value_cost

        unmeasured_cost = self.unmeasured_cost

        no_usage_groups = []
        for no_usage_groups_item_data in self.no_usage_groups:
            no_usage_groups_item = sent_object(
                "no_usage_groups_item_data", no_usage_groups_item_data
            )

            no_usage_groups.append(no_usage_groups_item)

        unmeasured_groups = []
        for unmeasured_groups_item_data in self.unmeasured_groups:
            unmeasured_groups_item = sent_object(
                "unmeasured_groups_item_data", unmeasured_groups_item_data
            )

            unmeasured_groups.append(unmeasured_groups_item)

        beyond_cap_group_count = self.beyond_cap_group_count

        beyond_cap_usage_percent = self.beyond_cap_usage_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "unmappedLabelsCost": unmapped_labels_cost,
                "noUsageCost": no_usage_cost,
                "beyondCapCost": beyond_cap_cost,
                "emptyJoinValueCost": empty_join_value_cost,
                "unmeasuredCost": unmeasured_cost,
                "noUsageGroups": no_usage_groups,
                "unmeasuredGroups": unmeasured_groups,
                "beyondCapGroupCount": beyond_cap_group_count,
                "beyondCapUsagePercent": beyond_cap_usage_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_coverage_group import AllocationCoverageGroup

        d = dict(src_dict)
        unmapped_labels_cost = d.pop("unmappedLabelsCost")

        no_usage_cost = d.pop("noUsageCost")

        beyond_cap_cost = d.pop("beyondCapCost")

        empty_join_value_cost = d.pop("emptyJoinValueCost")

        unmeasured_cost = d.pop("unmeasuredCost")

        no_usage_groups = []
        _no_usage_groups = d.pop("noUsageGroups")
        for no_usage_groups_item_data in _no_usage_groups:
            no_usage_groups_item = AllocationCoverageGroup.from_dict(
                no_usage_groups_item_data
            )

            no_usage_groups.append(no_usage_groups_item)

        unmeasured_groups = []
        _unmeasured_groups = d.pop("unmeasuredGroups")
        for unmeasured_groups_item_data in _unmeasured_groups:
            unmeasured_groups_item = AllocationCoverageGroup.from_dict(
                unmeasured_groups_item_data
            )

            unmeasured_groups.append(unmeasured_groups_item)

        beyond_cap_group_count = d.pop("beyondCapGroupCount")

        beyond_cap_usage_percent = d.pop("beyondCapUsagePercent")

        allocation_coverage_undistributed = cls(
            unmapped_labels_cost=unmapped_labels_cost,
            no_usage_cost=no_usage_cost,
            beyond_cap_cost=beyond_cap_cost,
            empty_join_value_cost=empty_join_value_cost,
            unmeasured_cost=unmeasured_cost,
            no_usage_groups=no_usage_groups,
            unmeasured_groups=unmeasured_groups,
            beyond_cap_group_count=beyond_cap_group_count,
            beyond_cap_usage_percent=beyond_cap_usage_percent,
        )

        return allocation_coverage_undistributed
