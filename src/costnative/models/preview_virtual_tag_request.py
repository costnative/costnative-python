from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
    from ..models.virtual_tag_value_mapping_request import VirtualTagValueMappingRequest


T = TypeVar("T", bound="PreviewVirtualTagRequest")


@_attrs_define
class PreviewVirtualTagRequest:
    """
    Attributes:
        workspace_id (str): The workspace whose cost to read.
        key (str): The virtual tag's key. At most 128 characters.
        provider_tag_keys (list[str] | Unset): The providers' tag keys to read before the rules, in order. The first one
            that holds a value gives the virtual tag its value. Without any, at least one rule is needed. At most 10.
        rules (list[VirtualTagRuleRequest] | Unset): The rules, in order, for cost that no tag key gives a value. The
            first one that matches gives its value. At most 50.
        value_mappings (list[VirtualTagValueMappingRequest] | Unset): The spellings that read as one value, whether a
            tag key or a rule gave them. At most 100.
        start_date (datetime.date | None | Unset): The first day of the window. Left out, the window is the 30 days up
            to `end_date`.
        end_date (datetime.date | None | Unset): The last day of the window, itself included. Left out, it is today in
            the workspace's calendar.
    """

    workspace_id: str
    key: str
    provider_tag_keys: list[str] | Unset = UNSET
    rules: list[VirtualTagRuleRequest] | Unset = UNSET
    value_mappings: list[VirtualTagValueMappingRequest] | Unset = UNSET
    start_date: datetime.date | None | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        key = self.key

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

        start_date: None | str | Unset
        if isinstance(self.start_date, Unset):
            start_date = UNSET
        elif isinstance(self.start_date, datetime.date):
            start_date = sent_day("start_date", self.start_date)

        else:
            start_date = self.start_date

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "key": key,
            }
        )
        if provider_tag_keys is not UNSET:
            field_dict["providerTagKeys"] = provider_tag_keys
        if rules is not UNSET:
            field_dict["rules"] = rules
        if value_mappings is not UNSET:
            field_dict["valueMappings"] = value_mappings
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.virtual_tag_rule_request import VirtualTagRuleRequest
        from ..models.virtual_tag_value_mapping_request import (
            VirtualTagValueMappingRequest,
        )

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        key = d.pop("key")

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

        def _parse_start_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_date_type_0 = datetime.date.fromisoformat(data)

                return start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        start_date = _parse_start_date(d.pop("startDate", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        preview_virtual_tag_request = cls(
            workspace_id=workspace_id,
            key=key,
            provider_tag_keys=provider_tag_keys,
            rules=rules,
            value_mappings=value_mappings,
            start_date=start_date,
            end_date=end_date,
        )

        return preview_virtual_tag_request
