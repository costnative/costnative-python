from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..types import UNSET, Unset

T = TypeVar("T", bound="MarkCostAlertFiringExpectedRequest")


@_attrs_define
class MarkCostAlertFiringExpectedRequest:
    """
    Attributes:
        note (None | str | Unset): Why the cost was expected, as the text of the note left on the cost reports. Left
            out, the note names the alert. At most 1000 characters.
        expected_until_date (datetime.date | None | Unset): The last day the cost is expected, from today and at most 90
            days after the day the firing measured. The note is then left on the whole workspace and keeps the alert quiet
            through that day. Left out, the note is left on the cost reports that show the alert's cost, and a later rise
            sets the alert off again.
    """

    note: None | str | Unset = UNSET
    expected_until_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        expected_until_date: None | str | Unset
        if isinstance(self.expected_until_date, Unset):
            expected_until_date = UNSET
        elif isinstance(self.expected_until_date, datetime.date):
            expected_until_date = sent_day(
                "expected_until_date", self.expected_until_date
            )

        else:
            expected_until_date = self.expected_until_date

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if note is not UNSET:
            field_dict["note"] = note
        if expected_until_date is not UNSET:
            field_dict["expectedUntilDate"] = expected_until_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        def _parse_expected_until_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_until_date_type_0 = datetime.date.fromisoformat(data)

                return expected_until_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expected_until_date = _parse_expected_until_date(
            d.pop("expectedUntilDate", UNSET)
        )

        mark_cost_alert_firing_expected_request = cls(
            note=note,
            expected_until_date=expected_until_date,
        )

        return mark_cost_alert_firing_expected_request
