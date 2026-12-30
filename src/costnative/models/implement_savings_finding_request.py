from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..types import UNSET, Unset

T = TypeVar("T", bound="ImplementSavingsFindingRequest")


@_attrs_define
class ImplementSavingsFindingRequest:
    """
    Attributes:
        implemented_date (datetime.date | None | Unset): The day the change was made, in the workspace's time zone, from
            90 days back to today. Left out or null, it is today.
    """

    implemented_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        implemented_date: None | str | Unset
        if isinstance(self.implemented_date, Unset):
            implemented_date = UNSET
        elif isinstance(self.implemented_date, datetime.date):
            implemented_date = sent_day("implemented_date", self.implemented_date)

        else:
            implemented_date = self.implemented_date

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if implemented_date is not UNSET:
            field_dict["implementedDate"] = implemented_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_implemented_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                implemented_date_type_0 = datetime.date.fromisoformat(data)

                return implemented_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        implemented_date = _parse_implemented_date(d.pop("implementedDate", UNSET))

        implement_savings_finding_request = cls(
            implemented_date=implemented_date,
        )

        return implement_savings_finding_request
