from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.amounts_withheld_reason import AmountsWithheldReason

if TYPE_CHECKING:
    from ..models.collection_month import CollectionMonth
    from ..models.collection_status_summary import CollectionStatusSummary
    from ..models.missing_range import MissingRange


T = TypeVar("T", bound="CollectionStatus")


@_attrs_define
class CollectionStatus:
    """
    Attributes:
        summary (CollectionStatusSummary): How fresh the connection's cost is and what is expected next.
        amounts_withheld_reason (AmountsWithheldReason | str | None): Why every amount is null for this token:
            `partOfConnection` when it reads only a part of the connection's cost or none. Null when amounts are shown,
            which takes managing connections (`manageConnections`) or reading the connection's whole cost in your workspaces
            (`viewCosts`).
        months (list[CollectionMonth]): The months your plan reaches back to, the current one first.
        missing_ranges (list[MissingRange]): The days, or whole months for cost that arrives by the month, that nothing
            was collected for, oldest first. A missing range does not mean the provider had no cost. Always empty for
            uploads.
    """

    summary: CollectionStatusSummary
    amounts_withheld_reason: AmountsWithheldReason | str | None
    months: list[CollectionMonth]
    missing_ranges: list[MissingRange]

    def to_dict(self) -> dict[str, Any]:
        summary = sent_object("summary", self.summary)

        amounts_withheld_reason: None | str
        amounts_withheld_reason = self.amounts_withheld_reason

        months = []
        for months_item_data in self.months:
            months_item = sent_object("months_item_data", months_item_data)

            months.append(months_item)

        missing_ranges = []
        for missing_ranges_item_data in self.missing_ranges:
            missing_ranges_item = sent_object(
                "missing_ranges_item_data", missing_ranges_item_data
            )

            missing_ranges.append(missing_ranges_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "summary": summary,
                "amountsWithheldReason": amounts_withheld_reason,
                "months": months,
                "missingRanges": missing_ranges,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.collection_month import CollectionMonth
        from ..models.collection_status_summary import CollectionStatusSummary
        from ..models.missing_range import MissingRange

        d = dict(src_dict)
        summary = CollectionStatusSummary.from_dict(d.pop("summary"))

        def _parse_amounts_withheld_reason(
            data: object,
        ) -> AmountsWithheldReason | str | None:
            if data is None:
                return data
            return cast(AmountsWithheldReason | str | None, data)

        amounts_withheld_reason = _parse_amounts_withheld_reason(
            d.pop("amountsWithheldReason")
        )

        months = []
        _months = d.pop("months")
        for months_item_data in _months:
            months_item = CollectionMonth.from_dict(months_item_data)

            months.append(months_item)

        missing_ranges = []
        _missing_ranges = d.pop("missingRanges")
        for missing_ranges_item_data in _missing_ranges:
            missing_ranges_item = MissingRange.from_dict(missing_ranges_item_data)

            missing_ranges.append(missing_ranges_item)

        collection_status = cls(
            summary=summary,
            amounts_withheld_reason=amounts_withheld_reason,
            months=months,
            missing_ranges=missing_ranges,
        )

        return collection_status
