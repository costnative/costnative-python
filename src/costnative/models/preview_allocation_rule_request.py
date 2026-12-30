from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..types import UNSET, Unset

T = TypeVar("T", bound="PreviewAllocationRuleRequest")


@_attrs_define
class PreviewAllocationRuleRequest:
    """
    Attributes:
        workspace_id (str): The workspace whose cost to preview the rule on.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included. A window covers at most 366 days.
        filter_ (str): The cost the rule would claim, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud' AND
            costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one condition and cannot read a
            virtual tag, a segment, tag compliance or a connection. The workspace's enabled rules read at most 8 lookup
            table columns between them, this one included.
        segment_id (str): The segment the claimed cost would go to, one of the same workspace.
        priority (int | Unset): The rule's place in the order. A lower one is tried first, and the older rule goes first
            when two are equal. Left out, it is `100`. From -1000000 to 1000000.
        allocation_rule_id (None | str | Unset): The allocation rule the preview edits, so the cost it already claims is
            not counted twice. Left out, the preview is of a new rule.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    filter_: str
    segment_id: str
    priority: int | Unset = UNSET
    allocation_rule_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        filter_ = self.filter_

        segment_id = self.segment_id

        priority = self.priority

        allocation_rule_id: None | str | Unset
        if isinstance(self.allocation_rule_id, Unset):
            allocation_rule_id = UNSET
        else:
            allocation_rule_id = self.allocation_rule_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "filter": filter_,
                "segmentId": segment_id,
            }
        )
        if priority is not UNSET:
            field_dict["priority"] = priority
        if allocation_rule_id is not UNSET:
            field_dict["allocationRuleId"] = allocation_rule_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        filter_ = d.pop("filter")

        segment_id = d.pop("segmentId")

        priority = d.pop("priority", UNSET)

        def _parse_allocation_rule_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        allocation_rule_id = _parse_allocation_rule_id(d.pop("allocationRuleId", UNSET))

        preview_allocation_rule_request = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            filter_=filter_,
            segment_id=segment_id,
            priority=priority,
            allocation_rule_id=allocation_rule_id,
        )

        return preview_allocation_rule_request
