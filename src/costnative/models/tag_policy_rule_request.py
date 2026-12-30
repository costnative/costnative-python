from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.tag_policy_allowed_values_request import TagPolicyAllowedValuesRequest


T = TypeVar("T", bound="TagPolicyRuleRequest")


@_attrs_define
class TagPolicyRuleRequest:
    """
    Attributes:
        required_tag_keys (list[str]): The tag keys that cost must carry with a value, each named once and of at most
            142 characters. From 1 to 20.
        provider (None | ProviderKey | str | Unset): The provider the rule applies to, by its key such as `aws`. Left
            out or null, it applies to every provider.
        account_ids (list[str] | None | Unset): The accounts the rule applies to, by the provider's own IDs, each named
            once and of at most 256 characters. Null or left out, it applies to every account. An empty list is refused. At
            most 50.
        allowed_tag_values (list[TagPolicyAllowedValuesRequest] | None | Unset): The required keys that take only
            certain values, each named once. Cost with another value there counts as cost without the key. Left out, null or
            empty, every required key takes any value, so a request that omits it clears the values the rule had. At most
            20.
    """

    required_tag_keys: list[str]
    provider: None | ProviderKey | str | Unset = UNSET
    account_ids: list[str] | None | Unset = UNSET
    allowed_tag_values: list[TagPolicyAllowedValuesRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        required_tag_keys = self.required_tag_keys

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        allowed_tag_values: list[dict[str, Any]] | None | Unset
        if isinstance(self.allowed_tag_values, Unset):
            allowed_tag_values = UNSET
        elif isinstance(self.allowed_tag_values, list):
            allowed_tag_values = []
            for allowed_tag_values_type_0_item_data in self.allowed_tag_values:
                allowed_tag_values_type_0_item = sent_object(
                    "allowed_tag_values_type_0_item_data",
                    allowed_tag_values_type_0_item_data,
                )

                allowed_tag_values.append(allowed_tag_values_type_0_item)

        else:
            allowed_tag_values = self.allowed_tag_values

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requiredTagKeys": required_tag_keys,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids
        if allowed_tag_values is not UNSET:
            field_dict["allowedTagValues"] = allowed_tag_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tag_policy_allowed_values_request import (
            TagPolicyAllowedValuesRequest,
        )

        d = dict(src_dict)
        required_tag_keys = cast(list[str], d.pop("requiredTagKeys"))

        def _parse_provider(data: object) -> None | ProviderKey | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | ProviderKey | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_account_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        def _parse_allowed_tag_values(
            data: object,
        ) -> list[TagPolicyAllowedValuesRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                allowed_tag_values_type_0 = []
                _allowed_tag_values_type_0 = data
                for allowed_tag_values_type_0_item_data in _allowed_tag_values_type_0:
                    allowed_tag_values_type_0_item = (
                        TagPolicyAllowedValuesRequest.from_dict(
                            allowed_tag_values_type_0_item_data
                        )
                    )

                    allowed_tag_values_type_0.append(allowed_tag_values_type_0_item)

                return allowed_tag_values_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TagPolicyAllowedValuesRequest] | None | Unset, data)

        allowed_tag_values = _parse_allowed_tag_values(d.pop("allowedTagValues", UNSET))

        tag_policy_rule_request = cls(
            required_tag_keys=required_tag_keys,
            provider=provider,
            account_ids=account_ids,
            allowed_tag_values=allowed_tag_values,
        )

        return tag_policy_rule_request
