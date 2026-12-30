from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="ConnectionCost")


@_attrs_define
class ConnectionCost:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        currency (None | str): The billing currency of the cost, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none, when a connection billed in several has an entry for each.
        cost (str): The connection's cost over the window.
    """

    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    currency: None | str
    cost: str

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        currency: None | str
        currency = self.currency

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "currency": currency,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        cost = d.pop("cost")

        connection_cost = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            currency=currency,
            cost=cost,
        )

        return connection_cost
