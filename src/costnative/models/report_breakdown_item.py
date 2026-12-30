from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportBreakdownItem")


@_attrs_define
class ReportBreakdownItem:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order. Empty for a report with no
            grouping and for the remainder.
        currency (None | str): The billing currency of the group, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none.
        is_other (bool): Whether it is the remainder: every group past the largest ones, added together.
        cost (None | str): The group's cost over the window. It never counts an estimate, so a group known only from
            estimates answers `0`. Null unless the report measures cost.
        quantity (float | None): The quantity used, in `unit`, or the number counted. Null when the report measures
            cost.
        percent (float): The group's share of the total in percent. For usage it is the share of its unit's total, and
            with more than one currency the share of its currency's total.
        unit (None | str): The unit the group's quantity is counted in, such as `GB-Mo`. Null unless the report measures
            usage.
        previous_cost (None | str): The group's part of `summary.previousCost`, `0` when it had none. Null when the
            summary has no such figure.
        previous_quantity (float | None): The group's part of `summary.previousQuantity`, `0` when it had none. Null
            when nothing is compared and when the report measures cost.
        compared_cost (None | str): The group's part of `summary.comparedCost`. Null when the whole windows are
            compared, where `cost` is that figure, and unless the report measures cost.
        compared_quantity (float | None): The group's part of `summary.comparedQuantity`. Null when the whole windows
            are compared, where `quantity` is that figure, and when the report measures cost.
        change_percent (float | None): The change in percent of `previous_cost`, or of `previous_quantity`. Null when
            that is zero or nothing is compared.
        unit_price (None | str): The price of one `unit`, in `summary.currency`: the group's cost divided by its
            quantity. A decimal string with 12 decimals, because the price of one token has more than the eight of an
            amount. Null unless the report measures usage, and when the quantity is zero or the cost cannot be stated in one
            currency.
        estimated_cost (None | str | Unset): The estimate for the window's days a connection billed by the month has not
            billed yet, on top of `cost`, `0` when it has none. The groups are then ordered by both together. Left out
            unless asked for with `includeEstimates=true`, and when no connection in the window has a day to estimate.
        shared_cost (None | str | Unset): How much of `cost` is the segment's share of shared cost, `0` for cost no
            segment takes. Left out unless `sharedCostDisplay` is `split`.
    """

    values: list[str]
    currency: None | str
    is_other: bool
    cost: None | str
    quantity: float | None
    percent: float
    unit: None | str
    previous_cost: None | str
    previous_quantity: float | None
    compared_cost: None | str
    compared_quantity: float | None
    change_percent: float | None
    unit_price: None | str
    estimated_cost: None | str | Unset = UNSET
    shared_cost: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        currency: None | str
        currency = self.currency

        is_other = self.is_other

        cost: None | str
        cost = self.cost

        quantity: float | None
        quantity = self.quantity

        percent = self.percent

        unit: None | str
        unit = self.unit

        previous_cost: None | str
        previous_cost = self.previous_cost

        previous_quantity: float | None
        previous_quantity = self.previous_quantity

        compared_cost: None | str
        compared_cost = self.compared_cost

        compared_quantity: float | None
        compared_quantity = self.compared_quantity

        change_percent: float | None
        change_percent = self.change_percent

        unit_price: None | str
        unit_price = self.unit_price

        estimated_cost: None | str | Unset
        if isinstance(self.estimated_cost, Unset):
            estimated_cost = UNSET
        else:
            estimated_cost = self.estimated_cost

        shared_cost: None | str | Unset
        if isinstance(self.shared_cost, Unset):
            shared_cost = UNSET
        else:
            shared_cost = self.shared_cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "currency": currency,
                "isOther": is_other,
                "cost": cost,
                "quantity": quantity,
                "percent": percent,
                "unit": unit,
                "previousCost": previous_cost,
                "previousQuantity": previous_quantity,
                "comparedCost": compared_cost,
                "comparedQuantity": compared_quantity,
                "changePercent": change_percent,
                "unitPrice": unit_price,
            }
        )
        if estimated_cost is not UNSET:
            field_dict["estimatedCost"] = estimated_cost
        if shared_cost is not UNSET:
            field_dict["sharedCost"] = shared_cost

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        is_other = d.pop("isOther")

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        def _parse_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        quantity = _parse_quantity(d.pop("quantity"))

        percent = d.pop("percent")

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        def _parse_previous_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_cost = _parse_previous_cost(d.pop("previousCost"))

        def _parse_previous_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        previous_quantity = _parse_previous_quantity(d.pop("previousQuantity"))

        def _parse_compared_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        compared_cost = _parse_compared_cost(d.pop("comparedCost"))

        def _parse_compared_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        compared_quantity = _parse_compared_quantity(d.pop("comparedQuantity"))

        def _parse_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_percent = _parse_change_percent(d.pop("changePercent"))

        def _parse_unit_price(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit_price = _parse_unit_price(d.pop("unitPrice"))

        def _parse_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_cost = _parse_estimated_cost(d.pop("estimatedCost", UNSET))

        def _parse_shared_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shared_cost = _parse_shared_cost(d.pop("sharedCost", UNSET))

        report_breakdown_item = cls(
            values=values,
            currency=currency,
            is_other=is_other,
            cost=cost,
            quantity=quantity,
            percent=percent,
            unit=unit,
            previous_cost=previous_cost,
            previous_quantity=previous_quantity,
            compared_cost=compared_cost,
            compared_quantity=compared_quantity,
            change_percent=change_percent,
            unit_price=unit_price,
            estimated_cost=estimated_cost,
            shared_cost=shared_cost,
        )

        return report_breakdown_item
