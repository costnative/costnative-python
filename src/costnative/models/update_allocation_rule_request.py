from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateAllocationRuleRequest")


@_attrs_define
class UpdateAllocationRuleRequest:
    """
    Attributes:
        name (str | Unset): The allocation rule's name. Spaces around it are removed. Left out, it stays as it is. At
            most 200 characters.
        priority (int | Unset): The rule's place in the order. A lower one is tried first, and the older rule goes first
            when two are equal. Left out, it stays as it is. From -1000000 to 1000000.
        filter_ (str | Unset): The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud'
            AND costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one condition and cannot
            read a virtual tag, a segment, tag compliance or a connection. The workspace's enabled rules read at most 8
            lookup table columns between them, and a change past that is refused. Left out, it stays as it is.
        segment_id (str | Unset): The segment the claimed cost goes to, one of the same workspace. Left out, it stays as
            it is.
        is_enabled (bool | Unset): Whether the rule claims cost. While it is off, the rule keeps its place in the order.
            Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    priority: int | Unset = UNSET
    filter_: str | Unset = UNSET
    segment_id: str | Unset = UNSET
    is_enabled: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        priority = self.priority

        filter_ = self.filter_

        segment_id = self.segment_id

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if priority is not UNSET:
            field_dict["priority"] = priority
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if segment_id is not UNSET:
            field_dict["segmentId"] = segment_id
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        priority = d.pop("priority", UNSET)

        filter_ = d.pop("filter", UNSET)

        segment_id = d.pop("segmentId", UNSET)

        is_enabled = d.pop("isEnabled", UNSET)

        update_allocation_rule_request = cls(
            name=name,
            priority=priority,
            filter_=filter_,
            segment_id=segment_id,
            is_enabled=is_enabled,
        )

        return update_allocation_rule_request
