from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.virtual_tag_value_source import VirtualTagValueSource

T = TypeVar("T", bound="TracedVirtualTag")


@_attrs_define
class TracedVirtualTag:
    """
    Attributes:
        virtual_tag_id (str): The virtual tag's ID.
        key (str): The virtual tag's key.
        value (None | str): The value the virtual tag gives the line, after its value mappings. Null when no tag key and
            no rule gives one and the virtual tag has no default.
        source (VirtualTagValueSource | str): What gave the value: a provider tag key the virtual tag collapses
            (`providerTagKey`), one of its rules (`rule`) or its default (`default`), which stands too when there is no
            value.
        tag_key (None | str): The provider tag key that gave the value. Null unless `source` is `providerTagKey`.
        rule_index (int | None): The rule that gave the value, counted from 0 in the virtual tag's order. Null unless
            `source` is `rule`.
        is_value_mapped (bool): Whether one of the virtual tag's value mappings changed the value.
    """

    virtual_tag_id: str
    key: str
    value: None | str
    source: VirtualTagValueSource | str
    tag_key: None | str
    rule_index: int | None
    is_value_mapped: bool

    def to_dict(self) -> dict[str, Any]:
        virtual_tag_id = self.virtual_tag_id

        key = self.key

        value: None | str
        value = self.value

        source = self.source

        tag_key: None | str
        tag_key = self.tag_key

        rule_index: int | None
        rule_index = self.rule_index

        is_value_mapped = self.is_value_mapped

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "virtualTagId": virtual_tag_id,
                "key": key,
                "value": value,
                "source": source,
                "tagKey": tag_key,
                "ruleIndex": rule_index,
                "isValueMapped": is_value_mapped,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        virtual_tag_id = d.pop("virtualTagId")

        key = d.pop("key")

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        source = d.pop("source")

        def _parse_tag_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tag_key = _parse_tag_key(d.pop("tagKey"))

        def _parse_rule_index(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        rule_index = _parse_rule_index(d.pop("ruleIndex"))

        is_value_mapped = d.pop("isValueMapped")

        traced_virtual_tag = cls(
            virtual_tag_id=virtual_tag_id,
            key=key,
            value=value,
            source=source,
            tag_key=tag_key,
            rule_index=rule_index,
            is_value_mapped=is_value_mapped,
        )

        return traced_virtual_tag
