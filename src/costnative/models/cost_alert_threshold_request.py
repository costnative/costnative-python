from __future__ import annotations

import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal
from ..types import UNSET, Unset

T = TypeVar("T", bound="CostAlertThresholdRequest")


@_attrs_define
class CostAlertThresholdRequest:
    """
    Attributes:
        amount (decimal.Decimal | str | None | Unset): An amount in the alert's currency, or a quantity of `usageUnit`
            for a condition on `usage`. A condition on `cost`, `unitCost` or `usage` takes it: with `comparisonMode` `none`
            it is the level, otherwise how much the figure has to change. For `anomaly` it is the smallest rise over the
            usual daily cost worth an alert, and `0` takes every one. 0 or more, below 10^20 and with at most 8 decimal
            places.
        percent (float | None | Unset): A percent. For a condition that compares it is the change relative to what the
            figure is compared with. With `comparisonMode` `none` it is the level of `grossMargin` or `commitmentCoverage`.
            For `tagCoverage` it is the coverage the alert is set off under, at most 100.
        percentage_points (float | None | Unset): By how many percentage points the margin has to change. Only a
            condition on `grossMargin` that compares takes it.
    """

    amount: decimal.Decimal | str | None | Unset = UNSET
    percent: float | None | Unset = UNSET
    percentage_points: float | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        amount: None | str | Unset
        if isinstance(self.amount, Unset):
            amount = UNSET
        elif isinstance(self.amount, (decimal.Decimal, float, int)):
            amount = sent_decimal("amount", self.amount)

        else:
            amount = self.amount

        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        percentage_points: float | None | Unset
        if isinstance(self.percentage_points, Unset):
            percentage_points = UNSET
        else:
            percentage_points = self.percentage_points

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percent is not UNSET:
            field_dict["percent"] = percent
        if percentage_points is not UNSET:
            field_dict["percentagePoints"] = percentage_points

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_amount(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        amount = _parse_amount(d.pop("amount", UNSET))

        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))

        def _parse_percentage_points(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percentage_points = _parse_percentage_points(d.pop("percentagePoints", UNSET))

        cost_alert_threshold_request = cls(
            amount=amount,
            percent=percent,
            percentage_points=percentage_points,
        )

        return cost_alert_threshold_request
