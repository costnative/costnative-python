from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.custom_cost_upload_format import CustomCostUploadFormat

if TYPE_CHECKING:
    from ..models.csv_column_mapping import CsvColumnMapping


T = TypeVar("T", bound="CustomProviderSetup")


@_attrs_define
class CustomProviderSetup:
    """
    Attributes:
        upload_format (CustomCostUploadFormat | str): What an upload holds: `focusCsv`, `mappedCsv` for a CSV in another
            layout, `eInvoice` or `hetznerStatement`. It cannot change while the provider has uploads.
        hetzner_customer_number (None | str): The Customer ID on your Hetzner invoices, a `K` and ten digits. Null for
            any format but `hetznerStatement`. It cannot change while the provider has uploads.
        column_mapping (CsvColumnMapping | None): Which columns of the CSV fill which cost fields. Only for `mappedCsv`,
            which takes no upload without one. It may change while the provider has uploads, and each upload keeps the one
            it was read with.
    """

    upload_format: CustomCostUploadFormat | str
    hetzner_customer_number: None | str
    column_mapping: CsvColumnMapping | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.csv_column_mapping import CsvColumnMapping

        upload_format = self.upload_format

        hetzner_customer_number: None | str
        hetzner_customer_number = self.hetzner_customer_number

        column_mapping: dict[str, Any] | None
        if isinstance(self.column_mapping, (CsvColumnMapping, Mapping)):
            column_mapping = sent_object("column_mapping", self.column_mapping)

        else:
            column_mapping = self.column_mapping

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "uploadFormat": upload_format,
                "hetznerCustomerNumber": hetzner_customer_number,
                "columnMapping": column_mapping,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.csv_column_mapping import CsvColumnMapping

        d = dict(src_dict)
        upload_format = d.pop("uploadFormat")

        def _parse_hetzner_customer_number(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        hetzner_customer_number = _parse_hetzner_customer_number(
            d.pop("hetznerCustomerNumber")
        )

        def _parse_column_mapping(data: object) -> CsvColumnMapping | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                column_mapping_type_0 = CsvColumnMapping.from_dict(data)

                return column_mapping_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CsvColumnMapping | None, data)

        column_mapping = _parse_column_mapping(d.pop("columnMapping"))

        custom_provider_setup = cls(
            upload_format=upload_format,
            hetzner_customer_number=hetzner_customer_number,
            column_mapping=column_mapping,
        )

        return custom_provider_setup
