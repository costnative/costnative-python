from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="MonthSettlement")


@_attrs_define
class MonthSettlement:
    """
    Attributes:
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        estimated_cost (str): What the month's days were estimated at, from the last month billed before it, without
            tax.
        billed_cost (str): What the provider billed for the month, without tax.
        difference (str): The billed cost less the estimate.
    """

    currency: str
    estimated_cost: str
    billed_cost: str
    difference: str

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        estimated_cost = self.estimated_cost

        billed_cost = self.billed_cost

        difference = self.difference

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "estimatedCost": estimated_cost,
                "billedCost": billed_cost,
                "difference": difference,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        currency = d.pop("currency")

        estimated_cost = d.pop("estimatedCost")

        billed_cost = d.pop("billedCost")

        difference = d.pop("difference")

        month_settlement = cls(
            currency=currency,
            estimated_cost=estimated_cost,
            billed_cost=billed_cost,
            difference=difference,
        )

        return month_settlement
