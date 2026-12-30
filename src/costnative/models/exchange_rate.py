from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day

T = TypeVar("T", bound="ExchangeRate")


@_attrs_define
class ExchangeRate:
    """
    Attributes:
        base_currency (str): The currency that is converted, as an ISO 4217 code.
        target_currency (str): The currency it is converted into, as an ISO 4217 code.
        rate (str): How many units of `target_currency` one unit of `base_currency` buys, as a decimal string rounded to
            eight decimals. That leaves few digits where a unit is worth very little, such as `IDR` into `EUR`, for which
            the inverse rate is more exact.
        effective_date (datetime.date): The day the rate was published for.
        source (str): Who publishes the rate, such as `ECB`.
    """

    base_currency: str
    target_currency: str
    rate: str
    effective_date: datetime.date
    source: str

    def to_dict(self) -> dict[str, Any]:
        base_currency = self.base_currency

        target_currency = self.target_currency

        rate = self.rate

        effective_date = sent_day("effective_date", self.effective_date)

        source = self.source

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "baseCurrency": base_currency,
                "targetCurrency": target_currency,
                "rate": rate,
                "effectiveDate": effective_date,
                "source": source,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        base_currency = d.pop("baseCurrency")

        target_currency = d.pop("targetCurrency")

        rate = d.pop("rate")

        effective_date = datetime.date.fromisoformat(d.pop("effectiveDate"))

        source = d.pop("source")

        exchange_rate = cls(
            base_currency=base_currency,
            target_currency=target_currency,
            rate=rate,
            effective_date=effective_date,
            source=source,
        )

        return exchange_rate
