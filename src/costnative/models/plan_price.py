from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.billing_interval import BillingInterval

T = TypeVar("T", bound="PlanPrice")


@_attrs_define
class PlanPrice:
    """
    Attributes:
        interval (BillingInterval | str): How often the price is billed: every `month` or every `year`.
        currency (str): The currency of the price, as an ISO 4217 code such as `EUR`.
        amount (str): The price for one interval.
    """

    interval: BillingInterval | str
    currency: str
    amount: str

    def to_dict(self) -> dict[str, Any]:
        interval = self.interval

        currency = self.currency

        amount = self.amount

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "interval": interval,
                "currency": currency,
                "amount": amount,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        interval = d.pop("interval")

        currency = d.pop("currency")

        amount = d.pop("amount")

        plan_price = cls(
            interval=interval,
            currency=currency,
            amount=amount,
        )

        return plan_price
