from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostAlertThreshold")


@_attrs_define
class CostAlertThreshold:
    """
    Attributes:
        amount (None | str): An amount in the alert's currency, or a quantity of `usageUnit` for a condition on `usage`:
            a level of `cost`, `unitCost` or `usage`, how much one of them has to change, or for `anomaly` the smallest rise
            over the usual daily cost. Null when the threshold has another unit.
        percent (float | None): A percent: the change relative to what the figure is compared with, or a level of
            `grossMargin`, `commitmentCoverage` or tag coverage. Null when the threshold has another unit.
        percentage_points (float | None): By how many percentage points `grossMargin` has to change. Null when the
            threshold has another unit.
    """

    amount: None | str
    percent: float | None
    percentage_points: float | None

    def to_dict(self) -> dict[str, Any]:
        amount: None | str
        amount = self.amount

        percent: float | None
        percent = self.percent

        percentage_points: float | None
        percentage_points = self.percentage_points

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "amount": amount,
                "percent": percent,
                "percentagePoints": percentage_points,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_amount(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        amount = _parse_amount(d.pop("amount"))

        def _parse_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        percent = _parse_percent(d.pop("percent"))

        def _parse_percentage_points(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        percentage_points = _parse_percentage_points(d.pop("percentagePoints"))

        cost_alert_threshold = cls(
            amount=amount,
            percent=percent,
            percentage_points=percentage_points,
        )

        return cost_alert_threshold
