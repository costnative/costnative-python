from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TraceCandidateRule")


@_attrs_define
class TraceCandidateRule:
    """
    Attributes:
        filter_ (str): The cost the rule would claim, as CQL such as `costs.service = 'Amazon Elastic Compute Cloud' AND
            costs.region = 'eu-central-1'` or as the cost filter document. It needs at least one condition and cannot read a
            virtual tag, a segment, tag compliance or a connection.
        segment_id (str): The segment the claimed cost would go to, one of the same workspace.
        priority (int | Unset): The rule's place in the order. A lower one is tried first, and the older rule goes first
            when two are equal. Left out, it is `100`. From -1000000 to 1000000.
    """

    filter_: str
    segment_id: str
    priority: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        filter_ = self.filter_

        segment_id = self.segment_id

        priority = self.priority

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filter": filter_,
                "segmentId": segment_id,
            }
        )
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        filter_ = d.pop("filter")

        segment_id = d.pop("segmentId")

        priority = d.pop("priority", UNSET)

        trace_candidate_rule = cls(
            filter_=filter_,
            segment_id=segment_id,
            priority=priority,
        )

        return trace_candidate_rule
