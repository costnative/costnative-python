from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.amounts_withheld_reason import AmountsWithheldReason
from ..models.custom_cost_upload_format import CustomCostUploadFormat
from ..models.custom_cost_upload_status import CustomCostUploadStatus

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.custom_cost_error import CustomCostError
    from ..models.custom_cost_upload_invoice import CustomCostUploadInvoice


T = TypeVar("T", bound="CustomCostUpload")


@_attrs_define
class CustomCostUpload:
    """
    Attributes:
        id (str): The upload's ID.
        status (CustomCostUploadStatus | str): How far the upload is: `pending`, `running`, `completed`,
            `partiallyCompleted` when some rows were left out for another line or a later upload, or `failed` when nothing
            was saved.
        file_name (str): The name of the file. For several files, the first one's name and how many more there were.
        file_size_bytes (int): The size of all its files together, in bytes.
        total_row_count (int): How many rows the upload held.
        accepted_row_count (int): How many rows were saved on every day they charge. One that conflicts with another
            line on any of its days does not count.
        error_count (int): How many errors were found, of which one row can have several.
        covered_start_date (datetime.date | None): The first day the upload has cost for. Once completed, a `focusCsv`
            or `mappedCsv` upload replaces earlier uploads from this day to `covered_end_date`. Null until it is processed
            and when it failed.
        covered_end_date (datetime.date | None): The last day the upload has cost for, itself included. Null until it is
            processed and when it failed.
        billed_totals (list[CurrencyAmount] | None): What the upload billed, one amount for each billing currency, by
            currency code. Null unless the token may manage connections (`manageConnections`) or read the custom provider's
            whole cost in its workspaces (`viewCosts`).
        amounts_withheld_reason (AmountsWithheldReason | str | None): Why `billed_totals` and `invoice` are left out for
            this token: `partOfConnection` when it reads only a part of the connection's cost or none. Null when it is shown
            both.
        format_ (CustomCostUploadFormat | str): What the upload holds: `focusCsv`, `mappedCsv`, `eInvoice` or
            `hetznerStatement`.
        invoice (CustomCostUploadInvoice | None): What the invoice of an e-invoice upload states. Null for every other
            upload, and whenever `billed_totals` is withheld.
        created_at (datetime.datetime): When the files were received.
        processed_at (datetime.datetime | None): When the upload was processed, or failed. Null until then.
        errors (list[CustomCostError] | None): The first errors found, while `error_count` counts them all. Empty when
            there are none. Null in a list of uploads, which does not read them.
    """

    id: str
    status: CustomCostUploadStatus | str
    file_name: str
    file_size_bytes: int
    total_row_count: int
    accepted_row_count: int
    error_count: int
    covered_start_date: datetime.date | None
    covered_end_date: datetime.date | None
    billed_totals: list[CurrencyAmount] | None
    amounts_withheld_reason: AmountsWithheldReason | str | None
    format_: CustomCostUploadFormat | str
    invoice: CustomCostUploadInvoice | None
    created_at: datetime.datetime
    processed_at: datetime.datetime | None
    errors: list[CustomCostError] | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.custom_cost_upload_invoice import CustomCostUploadInvoice

        id = self.id

        status = self.status

        file_name = self.file_name

        file_size_bytes = self.file_size_bytes

        total_row_count = self.total_row_count

        accepted_row_count = self.accepted_row_count

        error_count = self.error_count

        covered_start_date: None | str
        if isinstance(self.covered_start_date, datetime.date):
            covered_start_date = sent_day("covered_start_date", self.covered_start_date)

        else:
            covered_start_date = self.covered_start_date

        covered_end_date: None | str
        if isinstance(self.covered_end_date, datetime.date):
            covered_end_date = sent_day("covered_end_date", self.covered_end_date)

        else:
            covered_end_date = self.covered_end_date

        billed_totals: list[dict[str, Any]] | None
        if isinstance(self.billed_totals, list):
            billed_totals = []
            for billed_totals_type_0_item_data in self.billed_totals:
                billed_totals_type_0_item = sent_object(
                    "billed_totals_type_0_item_data", billed_totals_type_0_item_data
                )

                billed_totals.append(billed_totals_type_0_item)

        else:
            billed_totals = self.billed_totals

        amounts_withheld_reason: None | str
        amounts_withheld_reason = self.amounts_withheld_reason

        format_ = self.format_

        invoice: dict[str, Any] | None
        if isinstance(self.invoice, (CustomCostUploadInvoice, Mapping)):
            invoice = sent_object("invoice", self.invoice)

        else:
            invoice = self.invoice

        created_at = sent_instant("created_at", self.created_at)

        processed_at: None | str
        if isinstance(self.processed_at, datetime.datetime):
            processed_at = sent_instant("processed_at", self.processed_at)

        else:
            processed_at = self.processed_at

        errors: list[dict[str, Any]] | None
        if isinstance(self.errors, list):
            errors = []
            for errors_type_0_item_data in self.errors:
                errors_type_0_item = sent_object(
                    "errors_type_0_item_data", errors_type_0_item_data
                )

                errors.append(errors_type_0_item)

        else:
            errors = self.errors

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "fileName": file_name,
                "fileSizeBytes": file_size_bytes,
                "totalRowCount": total_row_count,
                "acceptedRowCount": accepted_row_count,
                "errorCount": error_count,
                "coveredStartDate": covered_start_date,
                "coveredEndDate": covered_end_date,
                "billedTotals": billed_totals,
                "amountsWithheldReason": amounts_withheld_reason,
                "format": format_,
                "invoice": invoice,
                "createdAt": created_at,
                "processedAt": processed_at,
                "errors": errors,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.custom_cost_error import CustomCostError
        from ..models.custom_cost_upload_invoice import CustomCostUploadInvoice

        d = dict(src_dict)
        id = d.pop("id")

        status = d.pop("status")

        file_name = d.pop("fileName")

        file_size_bytes = d.pop("fileSizeBytes")

        total_row_count = d.pop("totalRowCount")

        accepted_row_count = d.pop("acceptedRowCount")

        error_count = d.pop("errorCount")

        def _parse_covered_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                covered_start_date_type_0 = datetime.date.fromisoformat(data)

                return covered_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        covered_start_date = _parse_covered_start_date(d.pop("coveredStartDate"))

        def _parse_covered_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                covered_end_date_type_0 = datetime.date.fromisoformat(data)

                return covered_end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        covered_end_date = _parse_covered_end_date(d.pop("coveredEndDate"))

        def _parse_billed_totals(data: object) -> list[CurrencyAmount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                billed_totals_type_0 = []
                _billed_totals_type_0 = data
                for billed_totals_type_0_item_data in _billed_totals_type_0:
                    billed_totals_type_0_item = CurrencyAmount.from_dict(
                        billed_totals_type_0_item_data
                    )

                    billed_totals_type_0.append(billed_totals_type_0_item)

                return billed_totals_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CurrencyAmount] | None, data)

        billed_totals = _parse_billed_totals(d.pop("billedTotals"))

        def _parse_amounts_withheld_reason(
            data: object,
        ) -> AmountsWithheldReason | str | None:
            if data is None:
                return data
            return cast(AmountsWithheldReason | str | None, data)

        amounts_withheld_reason = _parse_amounts_withheld_reason(
            d.pop("amountsWithheldReason")
        )

        format_ = d.pop("format")

        def _parse_invoice(data: object) -> CustomCostUploadInvoice | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                invoice_type_0 = CustomCostUploadInvoice.from_dict(data)

                return invoice_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomCostUploadInvoice | None, data)

        invoice = _parse_invoice(d.pop("invoice"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_processed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                processed_at_type_0 = datetime.datetime.fromisoformat(data)

                return processed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        processed_at = _parse_processed_at(d.pop("processedAt"))

        def _parse_errors(data: object) -> list[CustomCostError] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                errors_type_0 = []
                _errors_type_0 = data
                for errors_type_0_item_data in _errors_type_0:
                    errors_type_0_item = CustomCostError.from_dict(
                        errors_type_0_item_data
                    )

                    errors_type_0.append(errors_type_0_item)

                return errors_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomCostError] | None, data)

        errors = _parse_errors(d.pop("errors"))

        custom_cost_upload = cls(
            id=id,
            status=status,
            file_name=file_name,
            file_size_bytes=file_size_bytes,
            total_row_count=total_row_count,
            accepted_row_count=accepted_row_count,
            error_count=error_count,
            covered_start_date=covered_start_date,
            covered_end_date=covered_end_date,
            billed_totals=billed_totals,
            amounts_withheld_reason=amounts_withheld_reason,
            format_=format_,
            invoice=invoice,
            created_at=created_at,
            processed_at=processed_at,
            errors=errors,
        )

        return custom_cost_upload
