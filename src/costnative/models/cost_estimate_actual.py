from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostEstimateActual")


@_attrs_define
class CostEstimateActual:
    """
    Attributes:
        monthly_cost_before (str): What was measured over the 30 days before the change was applied, as effective cost a
            month in the estimate's currency.
        monthly_cost_after (str): What was measured over the 30 days from the day the change was applied, as effective
            cost a month in the estimate's currency.
        monthly_change (str): The measured monthly cost after the change less the one before. Positive is a rise.
        monthly_variance (str): The measured change less the planned one. Positive means the change cost more than
            planned.
        billing_currency (None | str): The currency the provider bills in, as an ISO 4217 code. Null when no cost was
            found.
        exchange_rate (None | str): How many units of the estimate's currency one unit of `billing_currency` was
            converted into. It is one when nothing had to be converted.
    """

    monthly_cost_before: str
    monthly_cost_after: str
    monthly_change: str
    monthly_variance: str
    billing_currency: None | str
    exchange_rate: None | str

    def to_dict(self) -> dict[str, Any]:
        monthly_cost_before = self.monthly_cost_before

        monthly_cost_after = self.monthly_cost_after

        monthly_change = self.monthly_change

        monthly_variance = self.monthly_variance

        billing_currency: None | str
        billing_currency = self.billing_currency

        exchange_rate: None | str
        exchange_rate = self.exchange_rate

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "monthlyCostBefore": monthly_cost_before,
                "monthlyCostAfter": monthly_cost_after,
                "monthlyChange": monthly_change,
                "monthlyVariance": monthly_variance,
                "billingCurrency": billing_currency,
                "exchangeRate": exchange_rate,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        monthly_cost_before = d.pop("monthlyCostBefore")

        monthly_cost_after = d.pop("monthlyCostAfter")

        monthly_change = d.pop("monthlyChange")

        monthly_variance = d.pop("monthlyVariance")

        def _parse_billing_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billing_currency = _parse_billing_currency(d.pop("billingCurrency"))

        def _parse_exchange_rate(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        exchange_rate = _parse_exchange_rate(d.pop("exchangeRate"))

        cost_estimate_actual = cls(
            monthly_cost_before=monthly_cost_before,
            monthly_cost_after=monthly_cost_after,
            monthly_change=monthly_change,
            monthly_variance=monthly_variance,
            billing_currency=billing_currency,
            exchange_rate=exchange_rate,
        )

        return cost_estimate_actual
