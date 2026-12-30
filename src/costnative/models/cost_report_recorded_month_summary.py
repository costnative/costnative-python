from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.cost_measure import CostMeasure

T = TypeVar("T", bound="CostReportRecordedMonthSummary")


@_attrs_define
class CostReportRecordedMonthSummary:
    """
    Attributes:
        month (str): The month, as `YYYY-MM`.
        recorded_at (datetime.datetime): When the month was recorded.
        measure (CostMeasure | str): What the figures measure: `cost`, `usage`, `normalizedUsage` or `count`.
        total_cost (None | str): The month's cost as the report read it then, in `currency`. Null when the cost was in
            more than one currency, and unless `measure` is `cost`.
        total_quantity (float | None): The month's quantity or count as the report read it then. Null when it was in
            more than one unit, and when `measure` is `cost`.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the cost was in more than one
            currency.
    """

    month: str
    recorded_at: datetime.datetime
    measure: CostMeasure | str
    total_cost: None | str
    total_quantity: float | None
    currency: None | str

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        recorded_at = sent_instant("recorded_at", self.recorded_at)

        measure = self.measure

        total_cost: None | str
        total_cost = self.total_cost

        total_quantity: float | None
        total_quantity = self.total_quantity

        currency: None | str
        currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "recordedAt": recorded_at,
                "measure": measure,
                "totalCost": total_cost,
                "totalQuantity": total_quantity,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        month = d.pop("month")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))

        measure = d.pop("measure")

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_total_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        total_quantity = _parse_total_quantity(d.pop("totalQuantity"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        cost_report_recorded_month_summary = cls(
            month=month,
            recorded_at=recorded_at,
            measure=measure,
            total_cost=total_cost,
            total_quantity=total_quantity,
            currency=currency,
        )

        return cost_report_recorded_month_summary
