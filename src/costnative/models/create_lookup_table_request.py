from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.lookup_table_key_field import LookupTableKeyField
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.lookup_table_column_request import LookupTableColumnRequest
    from ..models.lookup_table_entry_request import LookupTableEntryRequest
    from ..models.lookup_table_pattern_request import LookupTablePatternRequest


T = TypeVar("T", bound="CreateLookupTableRequest")


@_attrs_define
class CreateLookupTableRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the lookup table in.
        name (str): The lookup table's name. Spaces around it are removed. At most 100 characters.
        key_field (LookupTableKeyField | str): The field of a cost line the table looks up: `subAccount`,
            `billingAccount`, `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
        columns (list[LookupTableColumnRequest]): The table's columns, each with a name of its own, which cost reports,
            filters and allocation rules can read. From 1 to 5.
        key_tag_key (None | str | Unset): The tag key the table looks up. Required when `key_field` is `tag`, refused
            otherwise. At most 142 characters.
        filter_ (None | str | Unset): Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the
            cost filter document. It can read the provider and the fields `key_field` takes. Left out, the table applies to
            all cost. At most 5 conditions.
        entries (list[LookupTableEntryRequest] | None | Unset): The values for each key. Left out, the table has no
            entries. At most 10,000.
        patterns (list[LookupTablePatternRequest] | None | Unset): The values for keys no entry in force names, in the
            order they are tried. Left out, the table has no patterns. At most 100.
    """

    workspace_id: str
    name: str
    key_field: LookupTableKeyField | str
    columns: list[LookupTableColumnRequest]
    key_tag_key: None | str | Unset = UNSET
    filter_: None | str | Unset = UNSET
    entries: list[LookupTableEntryRequest] | None | Unset = UNSET
    patterns: list[LookupTablePatternRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        key_field = self.key_field

        columns = []
        for columns_item_data in self.columns:
            columns_item = sent_object("columns_item_data", columns_item_data)

            columns.append(columns_item)

        key_tag_key: None | str | Unset
        if isinstance(self.key_tag_key, Unset):
            key_tag_key = UNSET
        else:
            key_tag_key = self.key_tag_key

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        entries: list[dict[str, Any]] | None | Unset
        if isinstance(self.entries, Unset):
            entries = UNSET
        elif isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = sent_object(
                    "entries_type_0_item_data", entries_type_0_item_data
                )

                entries.append(entries_type_0_item)

        else:
            entries = self.entries

        patterns: list[dict[str, Any]] | None | Unset
        if isinstance(self.patterns, Unset):
            patterns = UNSET
        elif isinstance(self.patterns, list):
            patterns = []
            for patterns_type_0_item_data in self.patterns:
                patterns_type_0_item = sent_object(
                    "patterns_type_0_item_data", patterns_type_0_item_data
                )

                patterns.append(patterns_type_0_item)

        else:
            patterns = self.patterns

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "keyField": key_field,
                "columns": columns,
            }
        )
        if key_tag_key is not UNSET:
            field_dict["keyTagKey"] = key_tag_key
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if entries is not UNSET:
            field_dict["entries"] = entries
        if patterns is not UNSET:
            field_dict["patterns"] = patterns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lookup_table_column_request import LookupTableColumnRequest
        from ..models.lookup_table_entry_request import LookupTableEntryRequest
        from ..models.lookup_table_pattern_request import LookupTablePatternRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        key_field = d.pop("keyField")

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = LookupTableColumnRequest.from_dict(columns_item_data)

            columns.append(columns_item)

        def _parse_key_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_tag_key = _parse_key_tag_key(d.pop("keyTagKey", UNSET))

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_entries(
            data: object,
        ) -> list[LookupTableEntryRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in _entries_type_0:
                    entries_type_0_item = LookupTableEntryRequest.from_dict(
                        entries_type_0_item_data
                    )

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookupTableEntryRequest] | None | Unset, data)

        entries = _parse_entries(d.pop("entries", UNSET))

        def _parse_patterns(
            data: object,
        ) -> list[LookupTablePatternRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                patterns_type_0 = []
                _patterns_type_0 = data
                for patterns_type_0_item_data in _patterns_type_0:
                    patterns_type_0_item = LookupTablePatternRequest.from_dict(
                        patterns_type_0_item_data
                    )

                    patterns_type_0.append(patterns_type_0_item)

                return patterns_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookupTablePatternRequest] | None | Unset, data)

        patterns = _parse_patterns(d.pop("patterns", UNSET))

        create_lookup_table_request = cls(
            workspace_id=workspace_id,
            name=name,
            key_field=key_field,
            columns=columns,
            key_tag_key=key_tag_key,
            filter_=filter_,
            entries=entries,
            patterns=patterns,
        )

        return create_lookup_table_request
