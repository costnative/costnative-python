from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.virtual_tag_rule import VirtualTagRule
    from ..models.virtual_tag_value_mapping import VirtualTagValueMapping


T = TypeVar("T", bound="VirtualTag")


@_attrs_define
class VirtualTag:
    """
    Attributes:
        id (str): The virtual tag's ID.
        workspace_id (str): The workspace the virtual tag is in.
        key (str): The virtual tag's key, which reports show as its name.
        description (None | str): What the virtual tag is for, in the words of whoever keeps it. Null when it has none.
        default_value (None | str): The value of cost that no tag key and no rule gives one. Null when such cost has
            none.
        provider_tag_keys (list[str]): The providers' tag keys read before the rules, in order. The first one that holds
            a value gives the virtual tag its value.
        rules (list[VirtualTagRule]): The rules, in order, for cost that no tag key gives a value. The first one that
            matches gives its value.
        value_mappings (list[VirtualTagValueMapping]): The spellings that read as one value, whether a tag key, a rule
            or the default gave them.
        owner_user_id (None | str): The member who answers for the virtual tag. Null when none is named or the account
            is gone.
        created_at (datetime.datetime): When the virtual tag was created.
        updated_at (datetime.datetime | None): When the definition last changed. A new owner does not count. Null before
            the first change.
    """

    id: str
    workspace_id: str
    key: str
    description: None | str
    default_value: None | str
    provider_tag_keys: list[str]
    rules: list[VirtualTagRule]
    value_mappings: list[VirtualTagValueMapping]
    owner_user_id: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        key = self.key

        description: None | str
        description = self.description

        default_value: None | str
        default_value = self.default_value

        provider_tag_keys = self.provider_tag_keys

        rules = []
        for rules_item_data in self.rules:
            rules_item = sent_object("rules_item_data", rules_item_data)

            rules.append(rules_item)

        value_mappings = []
        for value_mappings_item_data in self.value_mappings:
            value_mappings_item = sent_object(
                "value_mappings_item_data", value_mappings_item_data
            )

            value_mappings.append(value_mappings_item)

        owner_user_id: None | str
        owner_user_id = self.owner_user_id

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "key": key,
                "description": description,
                "defaultValue": default_value,
                "providerTagKeys": provider_tag_keys,
                "rules": rules,
                "valueMappings": value_mappings,
                "ownerUserId": owner_user_id,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule import VirtualTagRule
        from ..models.virtual_tag_value_mapping import VirtualTagValueMapping

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        key = d.pop("key")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        def _parse_default_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_value = _parse_default_value(d.pop("defaultValue"))

        provider_tag_keys = cast(list[str], d.pop("providerTagKeys"))

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = VirtualTagRule.from_dict(rules_item_data)

            rules.append(rules_item)

        value_mappings = []
        _value_mappings = d.pop("valueMappings")
        for value_mappings_item_data in _value_mappings:
            value_mappings_item = VirtualTagValueMapping.from_dict(
                value_mappings_item_data
            )

            value_mappings.append(value_mappings_item)

        def _parse_owner_user_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        owner_user_id = _parse_owner_user_id(d.pop("ownerUserId"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        virtual_tag = cls(
            id=id,
            workspace_id=workspace_id,
            key=key,
            description=description,
            default_value=default_value,
            provider_tag_keys=provider_tag_keys,
            rules=rules,
            value_mappings=value_mappings,
            owner_user_id=owner_user_id,
            created_at=created_at,
            updated_at=updated_at,
        )

        return virtual_tag
