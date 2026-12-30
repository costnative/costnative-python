from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.provider_key import ProviderKey

if TYPE_CHECKING:
    from ..models.tag_policy_allowed_values import TagPolicyAllowedValues


T = TypeVar("T", bound="TagPolicyRule")


@_attrs_define
class TagPolicyRule:
    """
    Attributes:
        provider (None | ProviderKey | str): The provider the rule applies to, by its key such as `aws`. Null when it
            applies to every provider.
        account_ids (list[str] | None): The accounts the rule applies to, by the provider's own IDs. Null when it
            applies to every account, and never empty.
        required_tag_keys (list[str]): The tag keys that cost must carry with a value.
        allowed_tag_values (list[TagPolicyAllowedValues]): The required keys that take only certain values, in the order
            of `required_tag_keys`. Cost with another value there counts as cost without the key. Empty when every key takes
            any value.
    """

    provider: None | ProviderKey | str
    account_ids: list[str] | None
    required_tag_keys: list[str]
    allowed_tag_values: list[TagPolicyAllowedValues]

    def to_dict(self) -> dict[str, Any]:
        provider: None | str
        provider = self.provider

        account_ids: list[str] | None
        if isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        required_tag_keys = self.required_tag_keys

        allowed_tag_values = []
        for allowed_tag_values_item_data in self.allowed_tag_values:
            allowed_tag_values_item = sent_object(
                "allowed_tag_values_item_data", allowed_tag_values_item_data
            )

            allowed_tag_values.append(allowed_tag_values_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "provider": provider,
                "accountIds": account_ids,
                "requiredTagKeys": required_tag_keys,
                "allowedTagValues": allowed_tag_values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.tag_policy_allowed_values import TagPolicyAllowedValues

        d = dict(src_dict)

        def _parse_provider(data: object) -> None | ProviderKey | str:
            if data is None:
                return data
            return cast(None | ProviderKey | str, data)

        provider = _parse_provider(d.pop("provider"))

        def _parse_account_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        account_ids = _parse_account_ids(d.pop("accountIds"))

        required_tag_keys = cast(list[str], d.pop("requiredTagKeys"))

        allowed_tag_values = []
        _allowed_tag_values = d.pop("allowedTagValues")
        for allowed_tag_values_item_data in _allowed_tag_values:
            allowed_tag_values_item = TagPolicyAllowedValues.from_dict(
                allowed_tag_values_item_data
            )

            allowed_tag_values.append(allowed_tag_values_item)

        tag_policy_rule = cls(
            provider=provider,
            account_ids=account_ids,
            required_tag_keys=required_tag_keys,
            allowed_tag_values=allowed_tag_values,
        )

        return tag_policy_rule
