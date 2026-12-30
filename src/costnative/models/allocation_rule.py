from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant

T = TypeVar("T", bound="AllocationRule")


@_attrs_define
class AllocationRule:
    """
    Attributes:
        id (str): The allocation rule's ID.
        workspace_id (str): The workspace the allocation rule is in.
        name (str): The allocation rule's name.
        priority (int): The rule's place in the order. A lower one is tried first, and the older rule goes first when
            two are equal.
        filter_ (str): The cost the rule claims, as the cost filter document.
        is_segment_shared (bool): Whether the claimed cost fills the pool of a shared segment, which is split across
            direct segments, rather than going to one direct segment.
        segment_id (str): The segment the claimed cost goes to.
        segment_name (None | str): The name of a direct segment's team or other owner, or a shared segment's own. Null
            when a shared segment has no name.
        cost_center (None | str): The segment's cost center. Null for a shared segment.
        is_enabled (bool): Whether the rule claims cost. While it is off, the rule keeps its place in the order.
        created_at (datetime.datetime): When the allocation rule was created.
        updated_at (datetime.datetime | None): When the allocation rule last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    priority: int
    filter_: str
    is_segment_shared: bool
    segment_id: str
    segment_name: None | str
    cost_center: None | str
    is_enabled: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        priority = self.priority

        filter_ = self.filter_

        is_segment_shared = self.is_segment_shared

        segment_id = self.segment_id

        segment_name: None | str
        segment_name = self.segment_name

        cost_center: None | str
        cost_center = self.cost_center

        is_enabled = self.is_enabled

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "priority": priority,
                "filter": filter_,
                "isSegmentShared": is_segment_shared,
                "segmentId": segment_id,
                "segmentName": segment_name,
                "costCenter": cost_center,
                "isEnabled": is_enabled,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        priority = d.pop("priority")

        filter_ = d.pop("filter")

        is_segment_shared = d.pop("isSegmentShared")

        segment_id = d.pop("segmentId")

        def _parse_segment_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        segment_name = _parse_segment_name(d.pop("segmentName"))

        def _parse_cost_center(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_center = _parse_cost_center(d.pop("costCenter"))

        is_enabled = d.pop("isEnabled")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        allocation_rule = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            priority=priority,
            filter_=filter_,
            is_segment_shared=is_segment_shared,
            segment_id=segment_id,
            segment_name=segment_name,
            cost_center=cost_center,
            is_enabled=is_enabled,
            created_at=created_at,
            updated_at=updated_at,
        )

        return allocation_rule
