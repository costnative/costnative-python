from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="ProviderUnstatedCost")


@_attrs_define
class ProviderUnstatedCost:
    """
    Attributes:
        provider (ProviderKey | str): The provider's key, such as `aws`.
        cost (None | str): The effective cost of the charges whose bill does not state the cost asked for. Null when the
            window holds more than one currency and the workspace converts none.
    """

    provider: ProviderKey | str
    cost: None | str

    def to_dict(self) -> dict[str, Any]:
        provider = self.provider

        cost: None | str
        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        provider = d.pop("provider")

        def _parse_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost = _parse_cost(d.pop("cost"))

        provider_unstated_cost = cls(
            provider=provider,
            cost=cost,
        )

        return provider_unstated_cost
