from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.lookup_table_value_source import LookupTableValueSource

T = TypeVar("T", bound="TracedLookupColumn")


@_attrs_define
class TracedLookupColumn:
    """
    Attributes:
        lookup_table_id (str): The lookup table's ID.
        lookup_table_name (str): The lookup table's name.
        column (str): The column's name.
        value (str): The column's value for the line, as a cost report grouped by the column shows it.
        source (LookupTableValueSource | str): What gave the value: the line's own tag (`tag`), an entry of the table
            (`entry`), a pattern of the table (`pattern`) or the column's default (`default`).
        entry_key (None | str): The key of the entry that applies to the line, or the expression of the pattern that
            does, even when the line's own tag gives the value. Null when neither applies.
        start_date (datetime.date | None): The first day that entry or pattern is in force. Null when it has no start or
            none applies.
        end_date (datetime.date | None): The last day that entry or pattern is in force, itself included. Null when it
            has no end or none applies.
    """

    lookup_table_id: str
    lookup_table_name: str
    column: str
    value: str
    source: LookupTableValueSource | str
    entry_key: None | str
    start_date: datetime.date | None
    end_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        lookup_table_id = self.lookup_table_id

        lookup_table_name = self.lookup_table_name

        column = self.column

        value = self.value

        source = self.source

        entry_key: None | str
        entry_key = self.entry_key

        start_date: None | str
        if isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "lookupTableId": lookup_table_id,
                "lookupTableName": lookup_table_name,
                "column": column,
                "value": value,
                "source": source,
                "entryKey": entry_key,
                "startDate": start_date,
                "endDate": end_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        lookup_table_id = d.pop("lookupTableId")

        lookup_table_name = d.pop("lookupTableName")

        column = d.pop("column")

        value = d.pop("value")

        source = d.pop("source")

        def _parse_entry_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        entry_key = _parse_entry_key(d.pop("entryKey"))

        def _parse_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        start_date = _parse_start_date(d.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(d.pop("endDate"))

        traced_lookup_column = cls(
            lookup_table_id=lookup_table_id,
            lookup_table_name=lookup_table_name,
            column=column,
            value=value,
            source=source,
            entry_key=entry_key,
            start_date=start_date,
            end_date=end_date,
        )

        return traced_lookup_column
