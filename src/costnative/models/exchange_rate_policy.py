from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant
from ..models.exchange_rate_method import ExchangeRateMethod

T = TypeVar("T", bound="ExchangeRatePolicy")


@_attrs_define
class ExchangeRatePolicy:
    """
    Attributes:
        id (str): The exchange rate policy's ID.
        method (ExchangeRateMethod | str): Which exchange rate converts a charge: `monthEndRate`, the one on the last
            day of its month, `monthlyAverage`, the average over its month, or `transactionDate`, the one on its own day.
        source (str): Who publishes the exchange rates, such as `ECB`.
        target_currency (str): The currency figures are converted into, as an ISO 4217 code.
        start_date (datetime.date): The first day the policy is in force.
        end_date (datetime.date | None): The last day the policy is in force, itself included. Null for the latest
            policy.
        set_at (datetime.datetime): When the policy was set.
        description (str): How the policy converts figures, as a sentence in English.
    """

    id: str
    method: ExchangeRateMethod | str
    source: str
    target_currency: str
    start_date: datetime.date
    end_date: datetime.date | None
    set_at: datetime.datetime
    description: str

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        method = self.method

        source = self.source

        target_currency = self.target_currency

        start_date = sent_day("start_date", self.start_date)

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        set_at = sent_instant("set_at", self.set_at)

        description = self.description

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "method": method,
                "source": source,
                "targetCurrency": target_currency,
                "startDate": start_date,
                "endDate": end_date,
                "setAt": set_at,
                "description": description,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        method = d.pop("method")

        source = d.pop("source")

        target_currency = d.pop("targetCurrency")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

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

        set_at = datetime.datetime.fromisoformat(d.pop("setAt"))

        description = d.pop("description")

        exchange_rate_policy = cls(
            id=id,
            method=method,
            source=source,
            target_currency=target_currency,
            start_date=start_date,
            end_date=end_date,
            set_at=set_at,
            description=description,
        )

        return exchange_rate_policy
