from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="GoogleSheetsMetricQueryRequest")


@_attrs_define
class GoogleSheetsMetricQueryRequest:
    """
    Attributes:
        spreadsheet_id (str): The ID of the spreadsheet, from its address.
        sheet (str): The name of the sheet in it.
        date_column (str): The column that holds the day.
        value_column (str): The column that holds the value.
        label_columns (list[str] | None | Unset): The columns that fill the metric's label columns. Left out, none does.
            At most 5.
    """

    spreadsheet_id: str
    sheet: str
    date_column: str
    value_column: str
    label_columns: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        spreadsheet_id = self.spreadsheet_id

        sheet = self.sheet

        date_column = self.date_column

        value_column = self.value_column

        label_columns: list[str] | None | Unset
        if isinstance(self.label_columns, Unset):
            label_columns = UNSET
        elif isinstance(self.label_columns, list):
            label_columns = self.label_columns

        else:
            label_columns = self.label_columns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spreadsheetId": spreadsheet_id,
                "sheet": sheet,
                "dateColumn": date_column,
                "valueColumn": value_column,
            }
        )
        if label_columns is not UNSET:
            field_dict["labelColumns"] = label_columns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        spreadsheet_id = d.pop("spreadsheetId")

        sheet = d.pop("sheet")

        date_column = d.pop("dateColumn")

        value_column = d.pop("valueColumn")

        def _parse_label_columns(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                label_columns_type_0 = cast(list[str], data)

                return label_columns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        label_columns = _parse_label_columns(d.pop("labelColumns", UNSET))

        google_sheets_metric_query_request = cls(
            spreadsheet_id=spreadsheet_id,
            sheet=sheet,
            date_column=date_column,
            value_column=value_column,
            label_columns=label_columns,
        )

        return google_sheets_metric_query_request
