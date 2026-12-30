from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="RecordedMonthRow")


@_attrs_define
class RecordedMonthRow:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order. Empty for a report with no
            grouping and for the remainder.
        currency (None | str): The billing currency of the group, as an ISO 4217 code. Null unless the cost was in more
            than one currency.
        is_other (bool): Whether it is the remainder: every group past the largest ones, added together.
        cost (None | str): The group's cost in the month. Null unless `measure` is `cost`.
        quantity (float | None): The group's quantity or count in the month. Null when `measure` is `cost`.
        unit (None | str): The unit `quantity` is counted in, such as `GB-Mo`. Null for `cost` and `count`.
    """

    values: list[str]
    currency: None | str
    is_other: bool
    cost: None | str
    quantity: float | None
    unit: None | str

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        currency: None | str
        currency = self.currency

        is_other = self.is_other

        cost: None | str
        cost = self.cost

        quantity: float | None
        quantity = self.quantity

        unit: None | str
        unit = self.unit

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "currency": currency,
                "isOther": is_other,
                "cost": cost,
                "quantity": quantity,
                "unit": unit,
            }
        )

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

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        recorded_month_row = cls(
            values=values,
            currency=currency,
            is_other=is_other,
            cost=cost,
            quantity=quantity,
            unit=unit,
        )

        return recorded_month_row
