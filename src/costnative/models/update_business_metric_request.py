from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.metric_gap_fill import MetricGapFill
from ..models.metric_roll_up import MetricRollUp
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateBusinessMetricRequest")


@_attrs_define
class UpdateBusinessMetricRequest:
    """
    Attributes:
        name (str | Unset): The business metric's name. Spaces around it are removed. Left out, it stays as it is. From
            1 to 200 characters.
        unit (str | Unset): What the metric counts, in the singular, such as `customer`. It cannot change while a shared
            segment splits its cost by the metric. Spaces around it are removed. Left out, it stays as it is. From 1 to 50
            characters.
        roll_up (MetricRollUp | str | Unset): How days add up to a longer period in a cost report: `sum`, `average`,
            `maximum`, `minimum` or `last`. Left out, it stays as it is.
        gap_fill (MetricGapFill | str | Unset): What a day without a value counts as: `none`, `zero`, or `carryForward`
            for the last value of the 92 days before, which `sum` refuses. Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    unit: str | Unset = UNSET
    roll_up: MetricRollUp | str | Unset = UNSET
    gap_fill: MetricGapFill | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        unit = self.unit

        roll_up = self.roll_up

        gap_fill = self.gap_fill

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if unit is not UNSET:
            field_dict["unit"] = unit
        if roll_up is not UNSET:
            field_dict["rollUp"] = roll_up
        if gap_fill is not UNSET:
            field_dict["gapFill"] = gap_fill

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        unit = d.pop("unit", UNSET)

        roll_up = d.pop("rollUp", UNSET)

        gap_fill = d.pop("gapFill", UNSET)

        update_business_metric_request = cls(
            name=name,
            unit=unit,
            roll_up=roll_up,
            gap_fill=gap_fill,
        )

        return update_business_metric_request
