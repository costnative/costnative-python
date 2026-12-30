from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
    from ..models.virtual_tag_value_mapping_request import VirtualTagValueMappingRequest


T = TypeVar("T", bound="UpdateVirtualTagRequest")


@_attrs_define
class UpdateVirtualTagRequest:
    """
    Attributes:
        key (str | Unset): The virtual tag's key, which reports show as its name. No other virtual tag of the workspace
            may have it, and it cannot begin as the `k8s:` and `ai:` keys do. Left out, it stays as it is. At most 128
            characters.
        description (None | str | Unset): What the virtual tag is for, in the words of whoever keeps it. Null removes
            it. Left out, it stays as it is. At most 1000 characters.
        default_value (None | str | Unset): The value of cost that no tag key and no rule gives one. Null removes it,
            and such cost has none. Left out, it stays as it is. At most 256 characters.
        provider_tag_keys (list[str] | Unset): The providers' tag keys to read before the rules, in order, in place of
            the ones it has. An empty list removes them all, as long as one rule remains. Left out, they stay as they are.
            At most 10.
        rules (list[VirtualTagRuleRequest] | Unset): The rules, in order, in place of the ones it has. The first one
            that matches gives its value. An empty list removes them all, as long as one tag key remains. Left out, they
            stay as they are. At most 50.
        value_mappings (list[VirtualTagValueMappingRequest] | Unset): The spellings that read as one value, whether a
            tag key, a rule or the default gave them, in place of the ones the virtual tag has. An empty list removes them
            all. Left out, they stay as they are. At most 100.
        owner_user_id (None | str | Unset): The member who answers for the virtual tag, who must be able to view the
            workspace's virtual tags. Null removes the owner. Left out, it stays as it is.
    """

    key: str | Unset = UNSET
    description: None | str | Unset = UNSET
    default_value: None | str | Unset = UNSET
    provider_tag_keys: list[str] | Unset = UNSET
    rules: list[VirtualTagRuleRequest] | Unset = UNSET
    value_mappings: list[VirtualTagValueMappingRequest] | Unset = UNSET
    owner_user_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        default_value: None | str | Unset
        if isinstance(self.default_value, Unset):
            default_value = UNSET
        else:
            default_value = self.default_value

        provider_tag_keys: list[str] | Unset = UNSET
        if not isinstance(self.provider_tag_keys, Unset):
            provider_tag_keys = self.provider_tag_keys

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = sent_object("rules_item_data", rules_item_data)

                rules.append(rules_item)

        value_mappings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.value_mappings, Unset):
            value_mappings = []
            for value_mappings_item_data in self.value_mappings:
                value_mappings_item = sent_object(
                    "value_mappings_item_data", value_mappings_item_data
                )

                value_mappings.append(value_mappings_item)

        owner_user_id: None | str | Unset
        if isinstance(self.owner_user_id, Unset):
            owner_user_id = UNSET
        else:
            owner_user_id = self.owner_user_id

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if description is not UNSET:
            field_dict["description"] = description
        if default_value is not UNSET:
            field_dict["defaultValue"] = default_value
        if provider_tag_keys is not UNSET:
            field_dict["providerTagKeys"] = provider_tag_keys
        if rules is not UNSET:
            field_dict["rules"] = rules
        if value_mappings is not UNSET:
            field_dict["valueMappings"] = value_mappings
        if owner_user_id is not UNSET:
            field_dict["ownerUserId"] = owner_user_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
        from ..models.virtual_tag_value_mapping_request import (
            VirtualTagValueMappingRequest,
        )

        d = dict(src_dict)
        key = d.pop("key", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_default_value(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_value = _parse_default_value(d.pop("defaultValue", UNSET))

        provider_tag_keys = cast(list[str], d.pop("providerTagKeys", UNSET))

        _rules = d.pop("rules", UNSET)
        rules: list[VirtualTagRuleRequest] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = VirtualTagRuleRequest.from_dict(rules_item_data)

                rules.append(rules_item)

        _value_mappings = d.pop("valueMappings", UNSET)
        value_mappings: list[VirtualTagValueMappingRequest] | Unset = UNSET
        if _value_mappings is not UNSET:
            value_mappings = []
            for value_mappings_item_data in _value_mappings:
                value_mappings_item = VirtualTagValueMappingRequest.from_dict(
                    value_mappings_item_data
                )

                value_mappings.append(value_mappings_item)

        def _parse_owner_user_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        owner_user_id = _parse_owner_user_id(d.pop("ownerUserId", UNSET))

        update_virtual_tag_request = cls(
            key=key,
            description=description,
            default_value=default_value,
            provider_tag_keys=provider_tag_keys,
            rules=rules,
            value_mappings=value_mappings,
            owner_user_id=owner_user_id,
        )

        return update_virtual_tag_request
