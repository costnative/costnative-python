from __future__ import annotations

import datetime
import decimal
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_decimal, sent_instant
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiUsageItemRequest")


@_attrs_define
class AiUsageItemRequest:
    """
    Attributes:
        used_at (datetime.datetime): When the tokens were used. Required. Usage is kept by UTC day, and an item more
            than seven days old or more than a day ahead does not count.
        model (str): The model's API ID, with or without its release date, such as `claude-sonnet-4-5`. Required. A
            value with an `@` or of more than 256 characters is not kept.
        model_provider (None | str | Unset): The company that makes the model, in your own spelling, such as
            `anthropic`, `openai` or `google`. It is no provider key. Left out, it is taken from the model. A value with an
            `@` or of more than 256 characters is not kept.
        input_tokens (int | Unset): The input tokens, without those read from or written to the cache. OpenAI and Google
            count cached tokens in their input figure, so subtract them. From 0 to 1,000,000,000,000.
        output_tokens (int | Unset): The output tokens. From 0 to 1,000,000,000,000.
        cache_read_tokens (int | Unset): The input tokens read from the cache. From 0 to 1,000,000,000,000.
        cache_write_tokens (int | Unset): The input tokens written to the cache. From 0 to 1,000,000,000,000.
        feature (None | str | Unset): The feature of your product the call was for. A value with an `@` or of more than
            256 characters is not kept.
        team (None | str | Unset): The team the call was for. A value with an `@` or of more than 256 characters is not
            kept.
        customer_id (None | str | Unset): The ID of the customer account the call was for. Never send the name, address
            or ID of a person. A value with an `@` or of more than 256 characters is not kept.
        environment (None | str | Unset): Where the call ran, such as `production`. A value with an `@` or of more than
            256 characters is not kept.
        estimated_cost (decimal.Decimal | str | None | Unset): What the call cost, in `currency`, if you know. From 0 to
            1,000,000,000. Left out, Costnative works it out from the maker's list price, and the item has no cost when no
            price is known.
        currency (None | str | Unset): The currency of `estimated_cost`, as an ISO 4217 code. Only `USD` is taken,
            whatever the workspace's currency. Required with `estimated_cost`, and refused without it.
    """

    used_at: datetime.datetime
    model: str
    model_provider: None | str | Unset = UNSET
    input_tokens: int | Unset = UNSET
    output_tokens: int | Unset = UNSET
    cache_read_tokens: int | Unset = UNSET
    cache_write_tokens: int | Unset = UNSET
    feature: None | str | Unset = UNSET
    team: None | str | Unset = UNSET
    customer_id: None | str | Unset = UNSET
    environment: None | str | Unset = UNSET
    estimated_cost: decimal.Decimal | str | None | Unset = UNSET
    currency: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        used_at = sent_instant("used_at", self.used_at)

        model = self.model

        model_provider: None | str | Unset
        if isinstance(self.model_provider, Unset):
            model_provider = UNSET
        else:
            model_provider = self.model_provider

        input_tokens = self.input_tokens

        output_tokens = self.output_tokens

        cache_read_tokens = self.cache_read_tokens

        cache_write_tokens = self.cache_write_tokens

        feature: None | str | Unset
        if isinstance(self.feature, Unset):
            feature = UNSET
        else:
            feature = self.feature

        team: None | str | Unset
        if isinstance(self.team, Unset):
            team = UNSET
        else:
            team = self.team

        customer_id: None | str | Unset
        if isinstance(self.customer_id, Unset):
            customer_id = UNSET
        else:
            customer_id = self.customer_id

        environment: None | str | Unset
        if isinstance(self.environment, Unset):
            environment = UNSET
        else:
            environment = self.environment

        estimated_cost: None | str | Unset
        if isinstance(self.estimated_cost, Unset):
            estimated_cost = UNSET
        elif isinstance(self.estimated_cost, (decimal.Decimal, float, int)):
            estimated_cost = sent_decimal("estimated_cost", self.estimated_cost)

        else:
            estimated_cost = self.estimated_cost

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "usedAt": used_at,
                "model": model,
            }
        )
        if model_provider is not UNSET:
            field_dict["modelProvider"] = model_provider
        if input_tokens is not UNSET:
            field_dict["inputTokens"] = input_tokens
        if output_tokens is not UNSET:
            field_dict["outputTokens"] = output_tokens
        if cache_read_tokens is not UNSET:
            field_dict["cacheReadTokens"] = cache_read_tokens
        if cache_write_tokens is not UNSET:
            field_dict["cacheWriteTokens"] = cache_write_tokens
        if feature is not UNSET:
            field_dict["feature"] = feature
        if team is not UNSET:
            field_dict["team"] = team
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if environment is not UNSET:
            field_dict["environment"] = environment
        if estimated_cost is not UNSET:
            field_dict["estimatedCost"] = estimated_cost
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        used_at = datetime.datetime.fromisoformat(d.pop("usedAt"))

        model = d.pop("model")

        def _parse_model_provider(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        model_provider = _parse_model_provider(d.pop("modelProvider", UNSET))

        input_tokens = d.pop("inputTokens", UNSET)

        output_tokens = d.pop("outputTokens", UNSET)

        cache_read_tokens = d.pop("cacheReadTokens", UNSET)

        cache_write_tokens = d.pop("cacheWriteTokens", UNSET)

        def _parse_feature(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        feature = _parse_feature(d.pop("feature", UNSET))

        def _parse_team(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team = _parse_team(d.pop("team", UNSET))

        def _parse_customer_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_id = _parse_customer_id(d.pop("customerId", UNSET))

        def _parse_environment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        environment = _parse_environment(d.pop("environment", UNSET))

        def _parse_estimated_cost(data: object) -> decimal.Decimal | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(decimal.Decimal | str | None | Unset, data)

        estimated_cost = _parse_estimated_cost(d.pop("estimatedCost", UNSET))

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        ai_usage_item_request = cls(
            used_at=used_at,
            model=model,
            model_provider=model_provider,
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            cache_read_tokens=cache_read_tokens,
            cache_write_tokens=cache_write_tokens,
            feature=feature,
            team=team,
            customer_id=customer_id,
            environment=environment,
            estimated_cost=estimated_cost,
            currency=currency,
        )

        return ai_usage_item_request
