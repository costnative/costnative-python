from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="VirtualTagPreviewValue")


@_attrs_define
class VirtualTagPreviewValue:
    """
    Attributes:
        value (None | str): The value. Null for the cost that no tag key and no rule matches.
        currency (None | str): The billing currency of the cost, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none, which gives each value a row for each currency.
        cost (str): The cost the value has over the window.
    """

    value: None | str
    currency: None | str
    cost: str

    def to_dict(self) -> dict[str, Any]:
        value: None | str
        value = self.value

        currency: None | str
        currency = self.currency

        cost = self.cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "value": value,
                "currency": currency,
                "cost": cost,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        cost = d.pop("cost")

        virtual_tag_preview_value = cls(
            value=value,
            currency=currency,
            cost=cost,
        )

        return virtual_tag_preview_value
