from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="MissingRange")


@_attrs_define
class MissingRange:
    """
    Attributes:
        start_date (datetime.date): The first day missing.
        end_date (datetime.date): The last day missing, itself included.
        account_count (int): How many of the connection's accounts, subscriptions or projects miss every one of these
            days.
    """

    start_date: datetime.date
    end_date: datetime.date
    account_count: int

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        account_count = self.account_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "endDate": end_date,
                "accountCount": account_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        account_count = d.pop("accountCount")

        missing_range = cls(
            start_date=start_date,
            end_date=end_date,
            account_count=account_count,
        )

        return missing_range
