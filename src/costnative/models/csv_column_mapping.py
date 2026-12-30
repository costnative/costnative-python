from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.csv_date_format import CsvDateFormat
from ..models.csv_encoding import CsvEncoding

T = TypeVar("T", bound="CsvColumnMapping")


@_attrs_define
class CsvColumnMapping:
    """
    Attributes:
        columns (dict[str, str]): The header of the column each FOCUS cost field is read from, by the field's name, such
            as `BilledCost`. `ChargePeriodStart` and `BilledCost` are required here, and `BillingCurrency`, `ServiceName`
            and `ChargeCategory` either here or in `values`. A header has at most 255 characters.
        values (dict[str, str]): The value each FOCUS cost field has on every row, by the field's name. A date and an
            amount come from a column. A value has at most 500 characters.
        tags (list[str]): The headers of the columns to keep as tags, each header the tag's key. At most 128, of at most
            128 characters each.
        delimiter (str): What separates the columns: a comma, a semicolon, a tab or a vertical bar.
        decimal_separator (str): What separates the decimals of a number: a point or a comma.
        date_format (CsvDateFormat | str): How dates are written, such as `dd.MM.yyyy` for 31.12.2026. `iso8601` is a
            date and time as ISO 8601 writes it, year first.
        is_period_end_inclusive (bool): Whether the column of `ChargePeriodEnd` names the last day a charge covers
            instead of the day after it.
        encoding (CsvEncoding | str): The text encoding of the file: `utf-8` or `windows-1252`.
    """

    columns: dict[str, str]
    values: dict[str, str]
    tags: list[str]
    delimiter: str
    decimal_separator: str
    date_format: CsvDateFormat | str
    is_period_end_inclusive: bool
    encoding: CsvEncoding | str

    def to_dict(self) -> dict[str, Any]:
        columns = self.columns

        values = self.values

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
                "values": values,
                "tags": tags,
                "delimiter": delimiter,
                "decimalSeparator": decimal_separator,
                "dateFormat": date_format,
                "isPeriodEndInclusive": is_period_end_inclusive,
                "encoding": encoding,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        columns = d.pop("columns")

        values = d.pop("values")

        tags = cast(list[str], d.pop("tags"))

        delimiter = d.pop("delimiter")

        decimal_separator = d.pop("decimalSeparator")

        date_format = d.pop("dateFormat")

        is_period_end_inclusive = d.pop("isPeriodEndInclusive")

        encoding = d.pop("encoding")

        csv_column_mapping = cls(
            columns=columns,
            values=values,
            tags=tags,
            delimiter=delimiter,
            decimal_separator=decimal_separator,
            date_format=date_format,
            is_period_end_inclusive=is_period_end_inclusive,
            encoding=encoding,
        )

        return csv_column_mapping
