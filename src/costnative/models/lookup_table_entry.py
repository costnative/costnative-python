from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="LookupTableEntry")


@_attrs_define
class LookupTableEntry:
    """
    Attributes:
        key (str): The value of the key field the entry is for, matched exactly, such as an account ID.
        values (dict[str, str]): The entry's values by the names of the table's columns, one for every column.
        start_date (datetime.date | None): The first day the entry is in force. Null when it is in force on every day
            before its end.
        end_date (datetime.date | None): The last day the entry is in force, itself included. Null when it has no end.
    """

    key: str
    values: dict[str, str]
    start_date: datetime.date | None
    end_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        values = self.values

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
                "key": key,
                "values": values,
                "startDate": start_date,
                "endDate": end_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        values = d.pop("values")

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

        lookup_table_entry = cls(
            key=key,
            values=values,
            start_date=start_date,
            end_date=end_date,
        )

        return lookup_table_entry
