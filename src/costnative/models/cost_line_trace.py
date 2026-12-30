from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.traced_allocation import TracedAllocation
    from ..models.traced_lookup_column import TracedLookupColumn
    from ..models.traced_virtual_tag import TracedVirtualTag


T = TypeVar("T", bound="CostLineTrace")


@_attrs_define
class CostLineTrace:
    """
    Attributes:
        virtual_tags (list[TracedVirtualTag]): The value each virtual tag of the workspace gives the line, by key.
        draft (None | TracedVirtualTag): The value the virtual tag's draft gives the line. Null when the request names
            no draft.
        allocation (TracedAllocation): The allocation rule that claims the line and the segment it goes to. Each is
            `null` when no rule claims it.
        is_claimed_by_candidate (bool | None): Whether the rule in the request would claim the line at its priority.
            Null when the request has none.
        lookups (list[TracedLookupColumn]): The value each column of the workspace's lookup tables gives the line, by
            table name and then in column order.
    """

    virtual_tags: list[TracedVirtualTag]
    draft: None | TracedVirtualTag
    allocation: TracedAllocation
    is_claimed_by_candidate: bool | None
    lookups: list[TracedLookupColumn]

    def to_dict(self) -> dict[str, Any]:
        from ..models.traced_virtual_tag import TracedVirtualTag

        virtual_tags = []
        for virtual_tags_item_data in self.virtual_tags:
            virtual_tags_item = sent_object(
                "virtual_tags_item_data", virtual_tags_item_data
            )

            virtual_tags.append(virtual_tags_item)

        draft: dict[str, Any] | None
        if isinstance(self.draft, (TracedVirtualTag, Mapping)):
            draft = sent_object("draft", self.draft)

        else:
            draft = self.draft

        allocation = sent_object("allocation", self.allocation)

        is_claimed_by_candidate: bool | None
        is_claimed_by_candidate = self.is_claimed_by_candidate

        lookups = []
        for lookups_item_data in self.lookups:
            lookups_item = sent_object("lookups_item_data", lookups_item_data)

            lookups.append(lookups_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "virtualTags": virtual_tags,
                "draft": draft,
                "allocation": allocation,
                "isClaimedByCandidate": is_claimed_by_candidate,
                "lookups": lookups,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_allocation import TracedAllocation
        from ..models.traced_lookup_column import TracedLookupColumn
        from ..models.traced_virtual_tag import TracedVirtualTag

        d = dict(src_dict)
        virtual_tags = []
        _virtual_tags = d.pop("virtualTags")
        for virtual_tags_item_data in _virtual_tags:
            virtual_tags_item = TracedVirtualTag.from_dict(virtual_tags_item_data)

            virtual_tags.append(virtual_tags_item)

        def _parse_draft(data: object) -> None | TracedVirtualTag:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                draft_type_0 = TracedVirtualTag.from_dict(data)

                return draft_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TracedVirtualTag, data)

        draft = _parse_draft(d.pop("draft"))

        allocation = TracedAllocation.from_dict(d.pop("allocation"))

        def _parse_is_claimed_by_candidate(data: object) -> bool | None:
            if data is None:
                return data
            return cast(bool | None, data)

        is_claimed_by_candidate = _parse_is_claimed_by_candidate(
            d.pop("isClaimedByCandidate")
        )

        lookups = []
        _lookups = d.pop("lookups")
        for lookups_item_data in _lookups:
            lookups_item = TracedLookupColumn.from_dict(lookups_item_data)

            lookups.append(lookups_item)

        cost_line_trace = cls(
            virtual_tags=virtual_tags,
            draft=draft,
            allocation=allocation,
            is_claimed_by_candidate=is_claimed_by_candidate,
            lookups=lookups,
        )

        return cost_line_trace
