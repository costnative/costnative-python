from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.lookup_table_key_field import LookupTableKeyField

if TYPE_CHECKING:
    from ..models.lookup_table_column import LookupTableColumn
    from ..models.lookup_table_entry import LookupTableEntry
    from ..models.lookup_table_pattern import LookupTablePattern


T = TypeVar("T", bound="LookupTable")


@_attrs_define
class LookupTable:
    """
    Attributes:
        id (str): The lookup table's ID.
        workspace_id (str): The workspace the lookup table is in.
        name (str): The lookup table's name.
        key_field (LookupTableKeyField | str): The field of a cost line the table looks up: `subAccount`,
            `billingAccount`, `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
        key_tag_key (None | str): The tag key the table looks up. Null unless `key_field` is `tag`.
        columns (list[LookupTableColumn]): The table's columns, whose names its entries and patterns give their values
            by.
        filter_ (None | str): Which cost the table applies to, as the cost filter document. Null when all of the
            workspace's cost does.
        entry_count (int | None): How many entries the table has. Null in a list of tables.
        entries (list[LookupTableEntry] | None): The table's entries, in the order they were sent. Null in a list of
            tables.
        patterns (list[LookupTablePattern]): The values for keys no entry in force names, in the order they are tried.
        created_at (datetime.datetime): When the lookup table was created.
        updated_at (datetime.datetime | None): When the lookup table last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    key_field: LookupTableKeyField | str
    key_tag_key: None | str
    columns: list[LookupTableColumn]
    filter_: None | str
    entry_count: int | None
    entries: list[LookupTableEntry] | None
    patterns: list[LookupTablePattern]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        key_field = self.key_field

        key_tag_key: None | str
        key_tag_key = self.key_tag_key

        columns = []
        for columns_item_data in self.columns:
            columns_item = sent_object("columns_item_data", columns_item_data)

            columns.append(columns_item)

        filter_: None | str
        filter_ = self.filter_

        entry_count: int | None
        entry_count = self.entry_count

        entries: list[dict[str, Any]] | None
        if isinstance(self.entries, list):
            entries = []
            for entries_type_0_item_data in self.entries:
                entries_type_0_item = sent_object(
                    "entries_type_0_item_data", entries_type_0_item_data
                )

                entries.append(entries_type_0_item)

        else:
            entries = self.entries

        patterns = []
        for patterns_item_data in self.patterns:
            patterns_item = sent_object("patterns_item_data", patterns_item_data)

            patterns.append(patterns_item)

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
                "name": name,
                "keyField": key_field,
                "keyTagKey": key_tag_key,
                "columns": columns,
                "filter": filter_,
                "entryCount": entry_count,
                "entries": entries,
                "patterns": patterns,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.lookup_table_column import LookupTableColumn
        from ..models.lookup_table_entry import LookupTableEntry
        from ..models.lookup_table_pattern import LookupTablePattern

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        key_field = d.pop("keyField")

        def _parse_key_tag_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key_tag_key = _parse_key_tag_key(d.pop("keyTagKey"))

        columns = []
        _columns = d.pop("columns")
        for columns_item_data in _columns:
            columns_item = LookupTableColumn.from_dict(columns_item_data)

            columns.append(columns_item)

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_entry_count(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        entry_count = _parse_entry_count(d.pop("entryCount"))

        def _parse_entries(data: object) -> list[LookupTableEntry] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                entries_type_0 = []
                _entries_type_0 = data
                for entries_type_0_item_data in _entries_type_0:
                    entries_type_0_item = LookupTableEntry.from_dict(
                        entries_type_0_item_data
                    )

                    entries_type_0.append(entries_type_0_item)

                return entries_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LookupTableEntry] | None, data)

        entries = _parse_entries(d.pop("entries"))

        patterns = []
        _patterns = d.pop("patterns")
        for patterns_item_data in _patterns:
            patterns_item = LookupTablePattern.from_dict(patterns_item_data)

            patterns.append(patterns_item)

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

        lookup_table = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            key_field=key_field,
            key_tag_key=key_tag_key,
            columns=columns,
            filter_=filter_,
            entry_count=entry_count,
            entries=entries,
            patterns=patterns,
            created_at=created_at,
            updated_at=updated_at,
        )

        return lookup_table
