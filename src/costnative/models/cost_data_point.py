from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant
from ..types import UNSET, Unset

T = TypeVar("T", bound="CostDataPoint")


@_attrs_define
class CostDataPoint:
    """
    Attributes:
        date (datetime.date): The first day of the row's bin. For a `cumulative` read, the day the row adds up to.
        hour (datetime.datetime | None): The hour, as the UTC instant it starts at. Null for a figure by the day.
        cost (str): The row's cost on the read's `costBasis`, effective cost unless the request names another, in
            `currency`. It never counts an estimate, so a row known only from estimates answers `0`.
        list_cost (str): The row's list cost, in `currency`.
        effective_cost (str): The row's effective cost, in `currency`.
        currency (str): The currency of the row's amounts, as an ISO 4217 code. It is the billing currency for cost no
            exchange rate converts and when the workspace converts none.
        dimensions (dict[str, str]): The row's value for each dimension of `groupBy`, by dimension, such as
            `serviceName` or `tag:team`. A value is empty for cost without one, such as a charge without the tag. The object
            is empty for a read with no grouping.
        quantity (float | None): The quantity used, in `unit`, or for the measure `count` the number counted. Null when
            the read measures cost.
        unit (None | str): The unit the quantity is counted in, such as `GB-Mo`. Null unless the read measures usage.
        estimated_cost (None | str | Unset): The estimate for the bin's days a connection billed by the month has not
            billed yet, on top of `cost`. It is `0` when there is nothing to estimate, by the hour and for any measure but
            `cost`. Left out unless asked for with `includeEstimates=true`.
    """

    date: datetime.date
    hour: datetime.datetime | None
    cost: str
    list_cost: str
    effective_cost: str
    currency: str
    dimensions: dict[str, str]
    quantity: float | None
    unit: None | str
    estimated_cost: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        cost = self.cost

        list_cost = self.list_cost

        effective_cost = self.effective_cost

        currency = self.currency

        dimensions = self.dimensions

        quantity: float | None
        quantity = self.quantity

        unit: None | str
        unit = self.unit

        estimated_cost: None | str | Unset
        if isinstance(self.estimated_cost, Unset):
            estimated_cost = UNSET
        else:
            estimated_cost = self.estimated_cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "hour": hour,
                "cost": cost,
                "listCost": list_cost,
                "effectiveCost": effective_cost,
                "currency": currency,
                "dimensions": dimensions,
                "quantity": quantity,
                "unit": unit,
            }
        )
        if estimated_cost is not UNSET:
            field_dict["estimatedCost"] = estimated_cost

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        def _parse_hour(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        hour = _parse_hour(d.pop("hour"))

        cost = d.pop("cost")

        list_cost = d.pop("listCost")

        effective_cost = d.pop("effectiveCost")

        currency = d.pop("currency")

        dimensions = d.pop("dimensions")

        def _parse_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        quantity = _parse_quantity(d.pop("quantity"))

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        def _parse_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_cost = _parse_estimated_cost(d.pop("estimatedCost", UNSET))

        cost_data_point = cls(
            date=date,
            hour=hour,
            cost=cost,
            list_cost=list_cost,
            effective_cost=effective_cost,
            currency=currency,
            dimensions=dimensions,
            quantity=quantity,
            unit=unit,
            estimated_cost=estimated_cost,
        )

        return cost_data_point
