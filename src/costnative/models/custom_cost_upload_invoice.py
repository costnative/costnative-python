from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.e_invoice_type import EInvoiceType

if TYPE_CHECKING:
    from ..models.custom_cost_upload_line_placements import (
        CustomCostUploadLinePlacements,
    )
    from ..models.custom_cost_upload_vat_breakdown import CustomCostUploadVatBreakdown


T = TypeVar("T", bound="CustomCostUploadInvoice")


@_attrs_define
class CustomCostUploadInvoice:
    """
    Attributes:
        number (str): The invoice number (BT-1).
        type_code (str): The document type code (BT-3): `380`, `326`, `384` or `381`.
        type_ (EInvoiceType | str): What the document is: an `invoice`, a `creditNote`, whose lines lower the cost, or a
            `correctedInvoice`, which replaces an earlier invoice.
        issue_date (datetime.date): The day the invoice was issued (BT-2).
        seller_name (str): The seller's name (BT-27).
        preceding_invoice_number (None | str): The number of the invoice this one credits or corrects (BT-25). Null when
            it names none.
        currency (str): The currency of the invoice, as an ISO 4217 code such as `EUR` (BT-5).
        net_total (str): The total without VAT in `currency` (BT-109). This is the cost the upload adds.
        vat_total (str): The VAT in `currency` (BT-110). It never counts as cost.
        gross_total (str): The total with VAT in `currency` (BT-112).
        vat_currency (None | str): The currency the VAT is accounted in, where it differs from `currency` (BT-6). Null
            when it does not.
        vat_total_in_vat_currency (None | str): The VAT in `vat_currency` (BT-111). Null without one.
        vat_breakdown (list[CustomCostUploadVatBreakdown]): The VAT by category and rate (BG-23).
        is_reverse_charge (bool): Whether you account for the VAT yourself, because a line or the VAT breakdown has
            category `AE`.
        line_count (int): How many lines the invoice has.
        placements (CustomCostUploadLinePlacements): How many lines took their days from each of the dates an invoice
            can state.
    """

    number: str
    type_code: str
    type_: EInvoiceType | str
    issue_date: datetime.date
    seller_name: str
    preceding_invoice_number: None | str
    currency: str
    net_total: str
    vat_total: str
    gross_total: str
    vat_currency: None | str
    vat_total_in_vat_currency: None | str
    vat_breakdown: list[CustomCostUploadVatBreakdown]
    is_reverse_charge: bool
    line_count: int
    placements: CustomCostUploadLinePlacements

    def to_dict(self) -> dict[str, Any]:
        number = self.number

        type_code = self.type_code

        type_ = self.type_

        issue_date = sent_day("issue_date", self.issue_date)

        seller_name = self.seller_name

        preceding_invoice_number: None | str
        preceding_invoice_number = self.preceding_invoice_number

        currency = self.currency

        net_total = self.net_total

        vat_total = self.vat_total

        gross_total = self.gross_total

        vat_currency: None | str
        vat_currency = self.vat_currency

        vat_total_in_vat_currency: None | str
        vat_total_in_vat_currency = self.vat_total_in_vat_currency

        vat_breakdown = []
        for vat_breakdown_item_data in self.vat_breakdown:
            vat_breakdown_item = sent_object(
                "vat_breakdown_item_data", vat_breakdown_item_data
            )

            vat_breakdown.append(vat_breakdown_item)

        is_reverse_charge = self.is_reverse_charge

        line_count = self.line_count

        placements = sent_object("placements", self.placements)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "number": number,
                "typeCode": type_code,
                "type": type_,
                "issueDate": issue_date,
                "sellerName": seller_name,
                "precedingInvoiceNumber": preceding_invoice_number,
                "currency": currency,
                "netTotal": net_total,
                "vatTotal": vat_total,
                "grossTotal": gross_total,
                "vatCurrency": vat_currency,
                "vatTotalInVatCurrency": vat_total_in_vat_currency,
                "vatBreakdown": vat_breakdown,
                "isReverseCharge": is_reverse_charge,
                "lineCount": line_count,
                "placements": placements,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.custom_cost_upload_line_placements import (
            CustomCostUploadLinePlacements,
        )
        from ..models.custom_cost_upload_vat_breakdown import (
            CustomCostUploadVatBreakdown,
        )

        d = dict(src_dict)
        number = d.pop("number")

        type_code = d.pop("typeCode")

        type_ = d.pop("type")

        issue_date = datetime.date.fromisoformat(d.pop("issueDate"))

        seller_name = d.pop("sellerName")

        def _parse_preceding_invoice_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        preceding_invoice_number = _parse_preceding_invoice_number(
            d.pop("precedingInvoiceNumber")
        )

        currency = d.pop("currency")

        net_total = d.pop("netTotal")

        vat_total = d.pop("vatTotal")

        gross_total = d.pop("grossTotal")

        def _parse_vat_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vat_currency = _parse_vat_currency(d.pop("vatCurrency"))

        def _parse_vat_total_in_vat_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        vat_total_in_vat_currency = _parse_vat_total_in_vat_currency(
            d.pop("vatTotalInVatCurrency")
        )

        vat_breakdown = []
        _vat_breakdown = d.pop("vatBreakdown")
        for vat_breakdown_item_data in _vat_breakdown:
            vat_breakdown_item = CustomCostUploadVatBreakdown.from_dict(
                vat_breakdown_item_data
            )

            vat_breakdown.append(vat_breakdown_item)

        is_reverse_charge = d.pop("isReverseCharge")

        line_count = d.pop("lineCount")

        placements = CustomCostUploadLinePlacements.from_dict(d.pop("placements"))

        custom_cost_upload_invoice = cls(
            number=number,
            type_code=type_code,
            type_=type_,
            issue_date=issue_date,
            seller_name=seller_name,
            preceding_invoice_number=preceding_invoice_number,
            currency=currency,
            net_total=net_total,
            vat_total=vat_total,
            gross_total=gross_total,
            vat_currency=vat_currency,
            vat_total_in_vat_currency=vat_total_in_vat_currency,
            vat_breakdown=vat_breakdown,
            is_reverse_charge=is_reverse_charge,
            line_count=line_count,
            placements=placements,
        )

        return custom_cost_upload_invoice
