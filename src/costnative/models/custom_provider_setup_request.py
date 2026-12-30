from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.custom_cost_upload_format import CustomCostUploadFormat
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.csv_column_mapping_request import CsvColumnMappingRequest


T = TypeVar("T", bound="CustomProviderSetupRequest")


@_attrs_define
class CustomProviderSetupRequest:
    """
    Attributes:
        upload_format (CustomCostUploadFormat | str): What an upload holds: `focusCsv`, `mappedCsv` for a CSV in another
            layout, `eInvoice` or `hetznerStatement`. It cannot change while the provider has uploads.
        hetzner_customer_number (None | str | Unset): The Customer ID on your Hetzner invoices, a `K` and ten digits.
            Required for `hetznerStatement`, and refused for any other format. It cannot change while the provider has
            uploads.
        column_mapping (CsvColumnMappingRequest | None | Unset): Which columns of the CSV fill which cost fields. Only
            for `mappedCsv`, which takes no upload without one. It may change while the provider has uploads, and each
            upload keeps the one it was read with.
    """

    upload_format: CustomCostUploadFormat | str
    hetzner_customer_number: None | str | Unset = UNSET
    column_mapping: CsvColumnMappingRequest | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.csv_column_mapping_request import CsvColumnMappingRequest

        upload_format = self.upload_format

        hetzner_customer_number: None | str | Unset
        if isinstance(self.hetzner_customer_number, Unset):
            hetzner_customer_number = UNSET
        else:
            hetzner_customer_number = self.hetzner_customer_number

        column_mapping: dict[str, Any] | None | Unset
        if isinstance(self.column_mapping, Unset):
            column_mapping = UNSET
        elif isinstance(self.column_mapping, (CsvColumnMappingRequest, Mapping)):
            column_mapping = sent_object("column_mapping", self.column_mapping)

        else:
            column_mapping = self.column_mapping

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uploadFormat": upload_format,
            }
        )
        if hetzner_customer_number is not UNSET:
            field_dict["hetznerCustomerNumber"] = hetzner_customer_number
        if column_mapping is not UNSET:
            field_dict["columnMapping"] = column_mapping

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.csv_column_mapping_request import CsvColumnMappingRequest

        d = dict(src_dict)
        upload_format = d.pop("uploadFormat")

        def _parse_hetzner_customer_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        hetzner_customer_number = _parse_hetzner_customer_number(
            d.pop("hetznerCustomerNumber", UNSET)
        )

        def _parse_column_mapping(
            data: object,
        ) -> CsvColumnMappingRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                column_mapping_type_0 = CsvColumnMappingRequest.from_dict(data)

                return column_mapping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CsvColumnMappingRequest | None | Unset, data)

        column_mapping = _parse_column_mapping(d.pop("columnMapping", UNSET))

        custom_provider_setup_request = cls(
            upload_format=upload_format,
            hetzner_customer_number=hetzner_customer_number,
            column_mapping=column_mapping,
        )

        return custom_provider_setup_request
