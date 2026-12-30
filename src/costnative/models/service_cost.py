from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ServiceCost")


@_attrs_define
class ServiceCost:
    """
    Attributes:
        service_name (str): The provider's name for the service.
        currency (None | str): The billing currency of the cost, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none, when a service billed in several has an entry for each.
        cost (str): The service's cost over the window, in its own `currency`, or in the summary's when that is null.
        percent (float): The service's percent of the window's total cost, or of the total in its own currency when the
            workspace converts none.
    """

    service_name: str
    currency: None | str
    cost: str
    percent: float

    def to_dict(self) -> dict[str, Any]:
        service_name = self.service_name

        currency: None | str
        currency = self.currency

        cost = self.cost

        percent = self.percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "serviceName": service_name,
                "currency": currency,
                "cost": cost,
                "percent": percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        service_name = d.pop("serviceName")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        cost = d.pop("cost")

        percent = d.pop("percent")

        service_cost = cls(
            service_name=service_name,
            currency=currency,
            cost=cost,
            percent=percent,
        )

        return service_cost
