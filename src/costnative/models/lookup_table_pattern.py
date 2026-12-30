from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="LookupTablePattern")


@_attrs_define
class LookupTablePattern:
    """
    Attributes:
        pattern (str): A regular expression in RE2 syntax for the keys the pattern is for. It matches anywhere in the
            key and is case-sensitive unless it starts with `(?i)`.
        values (dict[str, str]): The pattern's values by the names of the table's columns, one for every column.
        start_date (datetime.date | None): The first day the pattern is in force. Null when it is in force on every day
            before its end.
        end_date (datetime.date | None): The last day the pattern is in force, itself included. Null when it has no end.
    """

    pattern: str
    values: dict[str, str]
    start_date: datetime.date | None
    end_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        pattern = self.pattern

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
                "pattern": pattern,
                "values": values,
                "startDate": start_date,
                "endDate": end_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        pattern = d.pop("pattern")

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

        lookup_table_pattern = cls(
            pattern=pattern,
            values=values,
            start_date=start_date,
            end_date=end_date,
        )

        return lookup_table_pattern
