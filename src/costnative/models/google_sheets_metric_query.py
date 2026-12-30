from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="GoogleSheetsMetricQuery")


@_attrs_define
class GoogleSheetsMetricQuery:
    """
    Attributes:
        spreadsheet_id (str): The ID of the spreadsheet, from its address.
        sheet (str): The name of the sheet in it.
        date_column (str): The column that holds the day.
        value_column (str): The column that holds the value.
        label_columns (list[str]): The columns that fill the metric's label columns. Empty when none does.
    """

    spreadsheet_id: str
    sheet: str
    date_column: str
    value_column: str
    label_columns: list[str]

    def to_dict(self) -> dict[str, Any]:
        spreadsheet_id = self.spreadsheet_id

        sheet = self.sheet

        date_column = self.date_column

        value_column = self.value_column

        label_columns = self.label_columns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "spreadsheetId": spreadsheet_id,
                "sheet": sheet,
                "dateColumn": date_column,
                "valueColumn": value_column,
                "labelColumns": label_columns,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        spreadsheet_id = d.pop("spreadsheetId")

        sheet = d.pop("sheet")

        date_column = d.pop("dateColumn")

        value_column = d.pop("valueColumn")

        label_columns = cast(list[str], d.pop("labelColumns"))

        google_sheets_metric_query = cls(
            spreadsheet_id=spreadsheet_id,
            sheet=sheet,
            date_column=date_column,
            value_column=value_column,
            label_columns=label_columns,
        )

        return google_sheets_metric_query
