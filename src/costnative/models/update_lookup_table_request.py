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


T = TypeVar("T", bound="UpdateLookupTableRequest")


@_attrs_define
class UpdateLookupTableRequest:
    """
    Attributes:
        name (str | Unset): The lookup table's name. Spaces around it are removed. Left out, it stays as it is. At most
            100 characters.
        key_field (LookupTableKeyField | str | Unset): The field of a cost line the table looks up: `subAccount`,
            `billingAccount`, `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
            `tag` needs a `key_tag_key`, and any other field drops the one the table has. Left out, it stays as it is.
        key_tag_key (None | str | Unset): The tag key the table looks up. A table with the `key_field` `tag` always
            names one, so `null` is refused there. A tag key is refused for any other field. Left out, it stays as it is. At
            most 142 characters.
        columns (list[LookupTableColumnRequest] | Unset): Replaces the table's columns. In another order, entries and
            patterns keep each value with its column. When a column is added, renamed or removed, send the `entries` and
            `patterns` the table has too, or an empty list to remove them. Left out, the columns stay as they are. From 1 to
            5.
        filter_ (None | str | Unset): Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the
            cost filter document. It can read the provider and the fields `key_field` takes. Null applies the table to all
            cost. Left out, it stays as it is. At most 5 conditions.
        entries (list[LookupTableEntryRequest] | Unset): Replaces the table's entries. An empty list removes them all,
            and null is refused. Left out, they stay as they are. At most 10,000.
        patterns (list[LookupTablePatternRequest] | Unset): Replaces the table's patterns, in the order they are tried.
            An empty list removes them all, and null is refused. Left out, they stay as they are. At most 100.
    """

    name: str | Unset = UNSET
    key_field: LookupTableKeyField | str | Unset = UNSET
    key_tag_key: None | str | Unset = UNSET
    columns: list[LookupTableColumnRequest] | Unset = UNSET
    filter_: None | str | Unset = UNSET
    entries: list[LookupTableEntryRequest] | Unset = UNSET
    patterns: list[LookupTablePatternRequest] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        key_field = self.key_field

        key_tag_key: None | str | Unset
        if isinstance(self.key_tag_key, Unset):
            key_tag_key = UNSET
        else:
            key_tag_key = self.key_tag_key

        columns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.columns, Unset):
            columns = []
            for columns_item_data in self.columns:
                columns_item = sent_object("columns_item_data", columns_item_data)

                columns.append(columns_item)

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        entries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.entries, Unset):
            entries = []
            for entries_item_data in self.entries:
                entries_item = sent_object("entries_item_data", entries_item_data)

                entries.append(entries_item)

        patterns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.patterns, Unset):
            patterns = []
            for patterns_item_data in self.patterns:
                patterns_item = sent_object("patterns_item_data", patterns_item_data)

                patterns.append(patterns_item)

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if key_field is not UNSET:
            field_dict["keyField"] = key_field
        if key_tag_key is not UNSET:
            field_dict["keyTagKey"] = key_tag_key
        if columns is not UNSET:
            field_dict["columns"] = columns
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
        name = d.pop("name", UNSET)

        key_field = d.pop("keyField", UNSET)

        def _parse_key_tag_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        key_tag_key = _parse_key_tag_key(d.pop("keyTagKey", UNSET))

        _columns = d.pop("columns", UNSET)
        columns: list[LookupTableColumnRequest] | Unset = UNSET
        if _columns is not UNSET:
            columns = []
            for columns_item_data in _columns:
                columns_item = LookupTableColumnRequest.from_dict(columns_item_data)

                columns.append(columns_item)

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        _entries = d.pop("entries", UNSET)
        entries: list[LookupTableEntryRequest] | Unset = UNSET
        if _entries is not UNSET:
            entries = []
            for entries_item_data in _entries:
                entries_item = LookupTableEntryRequest.from_dict(entries_item_data)

                entries.append(entries_item)

        _patterns = d.pop("patterns", UNSET)
        patterns: list[LookupTablePatternRequest] | Unset = UNSET
        if _patterns is not UNSET:
            patterns = []
            for patterns_item_data in _patterns:
                patterns_item = LookupTablePatternRequest.from_dict(patterns_item_data)

                patterns.append(patterns_item)

        update_lookup_table_request = cls(
            name=name,
            key_field=key_field,
            key_tag_key=key_tag_key,
            columns=columns,
            filter_=filter_,
            entries=entries,
            patterns=patterns,
        )

        return update_lookup_table_request
