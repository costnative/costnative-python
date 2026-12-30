from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AnomalySkuContributor")


@_attrs_define
class AnomalySkuContributor:
    """
    Attributes:
        sku (str): The SKU, such as an AWS usage type, as a cost report grouped by SKU names it.
        increase (str): What the SKU added to the increase, in the anomaly's currency.
    """

    sku: str
    increase: str

    def to_dict(self) -> dict[str, Any]:
        sku = self.sku

        increase = self.increase

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "sku": sku,
                "increase": increase,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        sku = d.pop("sku")

        increase = d.pop("increase")

        anomaly_sku_contributor = cls(
            sku=sku,
            increase=increase,
        )

        return anomaly_sku_contributor
