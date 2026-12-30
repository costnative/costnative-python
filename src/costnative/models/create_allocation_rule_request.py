from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateAllocationRuleRequest")


@_attrs_define
class CreateAllocationRuleRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the allocation rule in.
        name (str): The allocation rule's name. Spaces around it are removed. At most 200 characters.
        filter_ (str): The cost the rule claims, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud' AND
            costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one condition and cannot read a
            virtual tag, a segment, tag compliance or a connection. The workspace's enabled rules read at most 8 lookup
            table columns between them, and a rule past that is refused.
        segment_id (str): The segment the claimed cost goes to, one of the same workspace.
        priority (int | Unset): The rule's place in the order. A lower one is tried first, and the older rule goes first
            when two are equal. Left out, it is `100`. From -1000000 to 1000000. Default: 100.
        is_enabled (bool | Unset): Whether the rule claims cost. Left out, it is `true`. Default: True.
    """

    workspace_id: str
    name: str
    filter_: str
    segment_id: str
    priority: int | Unset = 100
    is_enabled: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        filter_ = self.filter_

        segment_id = self.segment_id

        priority = self.priority

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "filter": filter_,
                "segmentId": segment_id,
            }
        )
        if priority is not UNSET:
            field_dict["priority"] = priority
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        filter_ = d.pop("filter")

        segment_id = d.pop("segmentId")

        priority = d.pop("priority", UNSET)

        is_enabled = d.pop("isEnabled", UNSET)

        create_allocation_rule_request = cls(
            workspace_id=workspace_id,
            name=name,
            filter_=filter_,
            segment_id=segment_id,
            priority=priority,
            is_enabled=is_enabled,
        )

        return create_allocation_rule_request
