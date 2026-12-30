from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CustomCostUploadVatBreakdown")


@_attrs_define
class CustomCostUploadVatBreakdown:
    """
    Attributes:
        category_code (str): The VAT category code, such as `S`, `AE` or `E` (BT-118).
        rate_percent (float | None): The VAT rate in percent (BT-119). Null where the category has none.
        taxable_amount (str): The amount the VAT is worked out on in the invoice's currency (BT-116).
        tax_amount (str): The VAT on that amount in the invoice's currency (BT-117).
        exemption_reason_code (None | str): The code of the reason no VAT is charged, such as `VATEX-EU-AE` (BT-121).
            Null when none is stated.
    """

    category_code: str
    rate_percent: float | None
    taxable_amount: str
    tax_amount: str
    exemption_reason_code: None | str

    def to_dict(self) -> dict[str, Any]:
        category_code = self.category_code

        rate_percent: float | None
        rate_percent = self.rate_percent

        taxable_amount = self.taxable_amount

        tax_amount = self.tax_amount

        exemption_reason_code: None | str
        exemption_reason_code = self.exemption_reason_code

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "categoryCode": category_code,
                "ratePercent": rate_percent,
                "taxableAmount": taxable_amount,
                "taxAmount": tax_amount,
                "exemptionReasonCode": exemption_reason_code,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        category_code = d.pop("categoryCode")

        def _parse_rate_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        rate_percent = _parse_rate_percent(d.pop("ratePercent"))

        taxable_amount = d.pop("taxableAmount")

        tax_amount = d.pop("taxAmount")

        def _parse_exemption_reason_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        exemption_reason_code = _parse_exemption_reason_code(
            d.pop("exemptionReasonCode")
        )

        custom_cost_upload_vat_breakdown = cls(
            category_code=category_code,
            rate_percent=rate_percent,
            taxable_amount=taxable_amount,
            tax_amount=tax_amount,
            exemption_reason_code=exemption_reason_code,
        )

        return custom_cost_upload_vat_breakdown
