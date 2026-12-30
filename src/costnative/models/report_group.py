from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="ReportGroup")


@_attrs_define
class ReportGroup:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order. Empty for a report with no
            grouping and for the remainder.
        currency (None | str): The billing currency of the group, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none.
        is_other (bool): Whether it is the remainder: every group past the largest ones, added together.
        cost (None | str): The group's cost in the bin. It never counts an estimate, so a group known only from
            estimates answers `0`. Null unless the report measures cost.
        quantity (float | None): The quantity used, in `unit`, or the number counted. Null when the report measures
            cost.
        unit (None | str): The unit the group's quantity is counted in, such as `GB-Mo`. Null unless the report measures
            usage.
        estimated_cost (None | str | Unset): The estimate for the bin's days a connection billed by the month has not
            billed yet, on top of `cost`, `0` when it has none. Left out unless asked for with `includeEstimates=true`, and
            when no connection in the window has a day to estimate.
    """

    values: list[str]
    currency: None | str
    is_other: bool
    cost: None | str
    quantity: float | None
    unit: None | str
    estimated_cost: None | str | Unset = UNSET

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

        estimated_cost: None | str | Unset
        if isinstance(self.estimated_cost, Unset):
            estimated_cost = UNSET
        else:
            estimated_cost = self.estimated_cost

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
        if estimated_cost is not UNSET:
            field_dict["estimatedCost"] = estimated_cost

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

        def _parse_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        estimated_cost = _parse_estimated_cost(d.pop("estimatedCost", UNSET))

        report_group = cls(
            values=values,
            currency=currency,
            is_other=is_other,
            cost=cost,
            quantity=quantity,
            unit=unit,
            estimated_cost=estimated_cost,
        )

        return report_group
