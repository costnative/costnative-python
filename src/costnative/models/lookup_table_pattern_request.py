from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..types import UNSET, Unset

T = TypeVar("T", bound="LookupTablePatternRequest")


@_attrs_define
class LookupTablePatternRequest:
    """
    Attributes:
        pattern (str): A regular expression in RE2 syntax for the keys the pattern is for. It matches anywhere in the
            key and is case-sensitive unless it starts with `(?i)`. Two patterns with the same expression cannot cover the
            same day. At most 256 characters.
        values (dict[str, str]): The pattern's values by the names of the table's columns, one for every column, such as
            `{"team": "web"}`. None can be empty. At most 256 characters each.
        start_date (datetime.date | None | Unset): The first day the pattern is in force, from 1970-01-01 to 2149-06-05.
            Left out, it is in force on every day before its end.
        end_date (datetime.date | None | Unset): The last day the pattern is in force, itself included, from 1970-01-01
            to 2149-06-05. It cannot be before `start_date`. Left out, the pattern has no end.
    """

    pattern: str
    values: dict[str, str]
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        pattern = self.pattern

        values = self.values

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "pattern": pattern,
                "values": values,
            }
        )
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        pattern = d.pop("pattern")

        values = d.pop("values")

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        lookup_table_pattern_request = cls(
            pattern=pattern,
            values=values,
            start_date=start_date,
            end_date=end_date,
        )

        return lookup_table_pattern_request
