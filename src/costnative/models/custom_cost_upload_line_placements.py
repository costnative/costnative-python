from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CustomCostUploadLinePlacements")


@_attrs_define
class CustomCostUploadLinePlacements:
    """
    Attributes:
        line_period_count (int): How many lines took the days of their own period (BG-26).
        invoice_period_count (int): How many lines state no period and took the invoice's (BG-14).
        delivery_date_count (int): How many lines, with neither period stated, took the delivery date (BT-72).
        issue_date_count (int): How many lines, with none of these stated, took the day the invoice was issued (BT-2).
    """

    line_period_count: int
    invoice_period_count: int
    delivery_date_count: int
    issue_date_count: int

    def to_dict(self) -> dict[str, Any]:
        line_period_count = self.line_period_count

        invoice_period_count = self.invoice_period_count

        delivery_date_count = self.delivery_date_count

        issue_date_count = self.issue_date_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "linePeriodCount": line_period_count,
                "invoicePeriodCount": invoice_period_count,
                "deliveryDateCount": delivery_date_count,
                "issueDateCount": issue_date_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        line_period_count = d.pop("linePeriodCount")

        invoice_period_count = d.pop("invoicePeriodCount")

        delivery_date_count = d.pop("deliveryDateCount")

        issue_date_count = d.pop("issueDateCount")

        custom_cost_upload_line_placements = cls(
            line_period_count=line_period_count,
            invoice_period_count=invoice_period_count,
            delivery_date_count=delivery_date_count,
            issue_date_count=issue_date_count,
        )

        return custom_cost_upload_line_placements
