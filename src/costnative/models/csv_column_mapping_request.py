from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.csv_date_format import CsvDateFormat
from ..models.csv_encoding import CsvEncoding
from ..types import UNSET, Unset

T = TypeVar("T", bound="CsvColumnMappingRequest")


@_attrs_define
class CsvColumnMappingRequest:
    """
    Attributes:
        columns (dict[str, str]): The header of the column each FOCUS cost field is read from, by the field's name, such
            as `BilledCost`. `ChargePeriodStart` and `BilledCost` are required here, and `BillingCurrency`, `ServiceName`
            and `ChargeCategory` either here or in `values`. A header has at most 255 characters.
        values (dict[str, str] | Unset): The value each FOCUS cost field has on every row, by the field's name. A date
            and an amount come from a column. Left out, it is empty. A value has at most 500 characters.
        tags (list[str] | Unset): The headers of the columns to keep as tags, each header the tag's key. Left out, it is
            empty. At most 128, of at most 128 characters each.
        delimiter (str | Unset): What separates the columns: a comma, a semicolon, a tab or a vertical bar. Left out, it
            is a comma.
        decimal_separator (str | Unset): What separates the decimals of a number: a point or a comma. Left out, it is a
            point.
        date_format (CsvDateFormat | str | Unset): How dates are written, such as `dd.MM.yyyy` for 31.12.2026. `iso8601`
            is a date and time as ISO 8601 writes it, year first. Left out, it is `yyyy-MM-dd`.
        is_period_end_inclusive (bool | Unset): Whether the column of `ChargePeriodEnd` names the last day a charge
            covers instead of the day after it. Left out, it is `false`.
        encoding (CsvEncoding | str | Unset): The text encoding of the file: `utf-8` or `windows-1252`. Left out, it is
            `utf-8`.
    """

    columns: dict[str, str]
    values: dict[str, str] | Unset = UNSET
    tags: list[str] | Unset = UNSET
    delimiter: str | Unset = UNSET
    decimal_separator: str | Unset = UNSET
    date_format: CsvDateFormat | str | Unset = UNSET
    is_period_end_inclusive: bool | Unset = UNSET
    encoding: CsvEncoding | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        columns = self.columns

        values = self.values

        tags: list[str] | Unset = UNSET
        if not isinstance(self.tags, Unset):
            tags = self.tags

        delimiter = self.delimiter

        decimal_separator = self.decimal_separator

        date_format = self.date_format

        is_period_end_inclusive = self.is_period_end_inclusive

        encoding = self.encoding

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "columns": columns,
            }
        )
        if values is not UNSET:
            field_dict["values"] = values
        if tags is not UNSET:
            field_dict["tags"] = tags
        if delimiter is not UNSET:
            field_dict["delimiter"] = delimiter
        if decimal_separator is not UNSET:
            field_dict["decimalSeparator"] = decimal_separator
        if date_format is not UNSET:
            field_dict["dateFormat"] = date_format
        if is_period_end_inclusive is not UNSET:
            field_dict["isPeriodEndInclusive"] = is_period_end_inclusive
        if encoding is not UNSET:
            field_dict["encoding"] = encoding

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        columns = d.pop("columns")

        values = d.pop("values", UNSET)

        tags = cast(list[str], d.pop("tags", UNSET))

        delimiter = d.pop("delimiter", UNSET)

        decimal_separator = d.pop("decimalSeparator", UNSET)

        date_format = d.pop("dateFormat", UNSET)

        is_period_end_inclusive = d.pop("isPeriodEndInclusive", UNSET)

        encoding = d.pop("encoding", UNSET)

        csv_column_mapping_request = cls(
            columns=columns,
            values=values,
            tags=tags,
            delimiter=delimiter,
            decimal_separator=decimal_separator,
            date_format=date_format,
            is_period_end_inclusive=is_period_end_inclusive,
            encoding=encoding,
        )

        return csv_column_mapping_request
