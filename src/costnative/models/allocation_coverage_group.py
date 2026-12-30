from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="AllocationCoverageGroup")


@_attrs_define
class AllocationCoverageGroup:
    """
    Attributes:
        values (list[str]): The group's values of the cost fields the split matches usage by, in their order. Empty when
            the token may not read a restricted tag key among them.
        cost (str): The group's cost, or the part of it the metric did not count, in the billing currency.
        is_beyond_cap (bool): Whether the group has usage but is beyond those the split weighs.
    """

    values: list[str]
    cost: str
    is_beyond_cap: bool

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        cost = self.cost

        is_beyond_cap = self.is_beyond_cap

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "cost": cost,
                "isBeyondCap": is_beyond_cap,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        cost = d.pop("cost")

        is_beyond_cap = d.pop("isBeyondCap")

        allocation_coverage_group = cls(
            values=values,
            cost=cost,
            is_beyond_cap=is_beyond_cap,
        )

        return allocation_coverage_group
