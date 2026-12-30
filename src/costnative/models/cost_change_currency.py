from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.cost_change_component import CostChangeComponent
    from ..models.cost_change_split import CostChangeSplit


T = TypeVar("T", bound="CostChangeCurrency")


@_attrs_define
class CostChangeCurrency:
    """
    Attributes:
        currency (str): The currency the provider bills in, as an ISO 4217 code. Every amount beside it is in it.
        cost (str): The cost over the days compared of the month.
        previous_cost (str): The cost over the period before.
        change (str): The cost less the cost before. Positive is a rise.
        other_change (str): The change of everything past `components`, added together. The two add up to `change`.
        other_component_count (int): How many services, resources, accounts or segments `other_change` adds together.
        components (list[CostChangeComponent]): The largest changes, up or down, the largest first. `limit` of the
            request says how many.
        split (CostChangeSplit | None): Why the total moved: usage, rate or mix. Null when it could not be read.
        other_split (CostChangeSplit | None): Why `other_change` moved: usage, rate or mix. Null when it could not be
            read.
    """

    currency: str
    cost: str
    previous_cost: str
    change: str
    other_change: str
    other_component_count: int
    components: list[CostChangeComponent]
    split: CostChangeSplit | None
    other_split: CostChangeSplit | None

    def to_dict(self) -> dict[str, Any]:
        from ..models.cost_change_split import CostChangeSplit

        currency = self.currency

        cost = self.cost

        previous_cost = self.previous_cost

        change = self.change

        other_change = self.other_change

        other_component_count = self.other_component_count

        components = []
        for components_item_data in self.components:
            components_item = sent_object("components_item_data", components_item_data)

            components.append(components_item)

        split: dict[str, Any] | None
        if isinstance(self.split, (CostChangeSplit, Mapping)):
            split = sent_object("split", self.split)

        else:
            split = self.split

        other_split: dict[str, Any] | None
        if isinstance(self.other_split, (CostChangeSplit, Mapping)):
            other_split = sent_object("other_split", self.other_split)

        else:
            other_split = self.other_split

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "currency": currency,
                "cost": cost,
                "previousCost": previous_cost,
                "change": change,
                "otherChange": other_change,
                "otherComponentCount": other_component_count,
                "components": components,
                "split": split,
                "otherSplit": other_split,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_component import CostChangeComponent
        from ..models.cost_change_split import CostChangeSplit

        d = dict(src_dict)
        currency = d.pop("currency")

        cost = d.pop("cost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        other_change = d.pop("otherChange")

        other_component_count = d.pop("otherComponentCount")

        components = []
        _components = d.pop("components")
        for components_item_data in _components:
            components_item = CostChangeComponent.from_dict(components_item_data)

            components.append(components_item)

        def _parse_split(data: object) -> CostChangeSplit | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_type_0 = CostChangeSplit.from_dict(data)

                return split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostChangeSplit | None, data)

        split = _parse_split(d.pop("split"))

        def _parse_other_split(data: object) -> CostChangeSplit | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                other_split_type_0 = CostChangeSplit.from_dict(data)

                return other_split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CostChangeSplit | None, data)

        other_split = _parse_other_split(d.pop("otherSplit"))

        cost_change_currency = cls(
            currency=currency,
            cost=cost,
            previous_cost=previous_cost,
            change=change,
            other_change=other_change,
            other_component_count=other_component_count,
            components=components,
            split=split,
            other_split=other_split,
        )

        return cost_change_currency
