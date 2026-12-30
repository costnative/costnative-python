from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.plan_code import PlanCode
from ..models.plan_feature import PlanFeature

if TYPE_CHECKING:
    from ..models.plan_price import PlanPrice


T = TypeVar("T", bound="Plan")


@_attrs_define
class Plan:
    """
    Attributes:
        code (PlanCode | str): The plan: `free`, `pro`, `business`, `scale` or `custom`.
        name (str): The plan's name.
        currency (str): The currency of the spend ceiling, as an ISO 4217 code such as `EUR`.
        spend_ceiling (None | str): The tracked spend a month the plan covers. Null when it has no limit.
        history_days (int | None): How many days back cost can be read. Null when there is no limit.
        max_connections (int | None): How many connections an organization can have. Null when there is no limit.
        max_allocation_rules (int | None): How many allocation rules an organization can have. Null when there is no
            limit.
        features (list[PlanFeature | str]): What the plan includes beyond the basics, by names such as `slackChannel`.
        is_self_serve (bool): Whether you can move to the plan yourself at checkout.
        prices (list[PlanPrice]): Every price the plan is sold at, one for each interval and currency, the monthly one
            first. Empty for `custom`, whose price is agreed.
    """

    code: PlanCode | str
    name: str
    currency: str
    spend_ceiling: None | str
    history_days: int | None
    max_connections: int | None
    max_allocation_rules: int | None
    features: list[PlanFeature | str]
    is_self_serve: bool
    prices: list[PlanPrice]

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        name = self.name

        currency = self.currency

        spend_ceiling: None | str
        spend_ceiling = self.spend_ceiling

        history_days: int | None
        history_days = self.history_days

        max_connections: int | None
        max_connections = self.max_connections

        max_allocation_rules: int | None
        max_allocation_rules = self.max_allocation_rules

        features = self.features

        is_self_serve = self.is_self_serve

        prices = []
        for prices_item_data in self.prices:
            prices_item = sent_object("prices_item_data", prices_item_data)

            prices.append(prices_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "code": code,
                "name": name,
                "currency": currency,
                "spendCeiling": spend_ceiling,
                "historyDays": history_days,
                "maxConnections": max_connections,
                "maxAllocationRules": max_allocation_rules,
                "features": features,
                "isSelfServe": is_self_serve,
                "prices": prices,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.plan_price import PlanPrice

        d = dict(src_dict)
        code = d.pop("code")

        name = d.pop("name")

        currency = d.pop("currency")

        def _parse_spend_ceiling(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        spend_ceiling = _parse_spend_ceiling(d.pop("spendCeiling"))

        def _parse_history_days(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        history_days = _parse_history_days(d.pop("historyDays"))

        def _parse_max_connections(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_connections = _parse_max_connections(d.pop("maxConnections"))

        def _parse_max_allocation_rules(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        max_allocation_rules = _parse_max_allocation_rules(d.pop("maxAllocationRules"))

        features = cast(list[PlanFeature | str], d.pop("features"))

        is_self_serve = d.pop("isSelfServe")

        prices = []
        _prices = d.pop("prices")
        for prices_item_data in _prices:
            prices_item = PlanPrice.from_dict(prices_item_data)

            prices.append(prices_item)

        plan = cls(
            code=code,
            name=name,
            currency=currency,
            spend_ceiling=spend_ceiling,
            history_days=history_days,
            max_connections=max_connections,
            max_allocation_rules=max_allocation_rules,
            features=features,
            is_self_serve=is_self_serve,
            prices=prices,
        )

        return plan
