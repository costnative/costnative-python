from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.allocation_rule_preview_claim import AllocationRulePreviewClaim
    from ..models.allocation_rule_preview_segment_change import (
        AllocationRulePreviewSegmentChange,
    )


T = TypeVar("T", bound="AllocationRulePreviewCurrency")


@_attrs_define
class AllocationRulePreviewCurrency:
    """
    Attributes:
        currency (str): The currency the provider bills in, as an ISO 4217 code. Every amount beside it is in it.
        moved_cost (str): The billed cost the rule adds to what is allocated over the window. Negative when less is
            allocated than before.
        moved_record_count (int): How many cost records the rule adds to those allocated. Negative when fewer are.
        coverage_before_percent (float | None): The percent of the billed cost that is allocated without the change, to
            four decimals. Usually from 0 to 100, and outside it when credits make part of the cost negative. Null when the
            window's cost is zero.
        coverage_after_percent (float | None): The percent of the billed cost that would be allocated with the rule, to
            four decimals. Usually from 0 to 100, and outside it when credits make part of the cost negative. Null when the
            window's cost is zero.
        segment_changes (list[AllocationRulePreviewSegmentChange]): The segments whose allocated cost would change, the
            largest change first.
        matched_cost (str): The cost the rule's filter matches over the window, whichever rule claims it.
        earlier_claims (list[AllocationRulePreviewClaim]): The rules tried before it that claim part of the matched
            cost, the largest part first.
    """

    currency: str
    moved_cost: str
    moved_record_count: int
    coverage_before_percent: float | None
    coverage_after_percent: float | None
    segment_changes: list[AllocationRulePreviewSegmentChange]
    matched_cost: str
    earlier_claims: list[AllocationRulePreviewClaim]

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        moved_cost = self.moved_cost

        moved_record_count = self.moved_record_count

        coverage_before_percent: float | None
        coverage_before_percent = self.coverage_before_percent

        coverage_after_percent: float | None
        coverage_after_percent = self.coverage_after_percent

        segment_changes = []
        for segment_changes_item_data in self.segment_changes:
            segment_changes_item = sent_object(
                "segment_changes_item_data", segment_changes_item_data
            )

            segment_changes.append(segment_changes_item)

        matched_cost = self.matched_cost

        earlier_claims = []
        for earlier_claims_item_data in self.earlier_claims:
            earlier_claims_item = sent_object(
                "earlier_claims_item_data", earlier_claims_item_data
            )

            earlier_claims.append(earlier_claims_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "movedCost": moved_cost,
                "movedRecordCount": moved_record_count,
                "coverageBeforePercent": coverage_before_percent,
                "coverageAfterPercent": coverage_after_percent,
                "segmentChanges": segment_changes,
                "matchedCost": matched_cost,
                "earlierClaims": earlier_claims,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_rule_preview_claim import AllocationRulePreviewClaim
        from ..models.allocation_rule_preview_segment_change import (
            AllocationRulePreviewSegmentChange,
        )

        d = dict(src_dict)
        currency = d.pop("currency")

        moved_cost = d.pop("movedCost")

        moved_record_count = d.pop("movedRecordCount")

        def _parse_coverage_before_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        coverage_before_percent = _parse_coverage_before_percent(
            d.pop("coverageBeforePercent")
        )

        def _parse_coverage_after_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        coverage_after_percent = _parse_coverage_after_percent(
            d.pop("coverageAfterPercent")
        )

        segment_changes = []
        _segment_changes = d.pop("segmentChanges")
        for segment_changes_item_data in _segment_changes:
            segment_changes_item = AllocationRulePreviewSegmentChange.from_dict(
                segment_changes_item_data
            )

            segment_changes.append(segment_changes_item)

        matched_cost = d.pop("matchedCost")

        earlier_claims = []
        _earlier_claims = d.pop("earlierClaims")
        for earlier_claims_item_data in _earlier_claims:
            earlier_claims_item = AllocationRulePreviewClaim.from_dict(
                earlier_claims_item_data
            )

            earlier_claims.append(earlier_claims_item)

        allocation_rule_preview_currency = cls(
            currency=currency,
            moved_cost=moved_cost,
            moved_record_count=moved_record_count,
            coverage_before_percent=coverage_before_percent,
            coverage_after_percent=coverage_after_percent,
            segment_changes=segment_changes,
            matched_cost=matched_cost,
            earlier_claims=earlier_claims,
        )

        return allocation_rule_preview_currency
