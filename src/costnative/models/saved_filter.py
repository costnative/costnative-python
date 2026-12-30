from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant

T = TypeVar("T", bound="SavedFilter")


@_attrs_define
class SavedFilter:
    """
    Attributes:
        id (str): The saved filter's ID.
        workspace_id (str): The workspace the saved filter is in.
        name (str): The saved filter's name.
        filter_ (str): Which cost counts, as the cost filter document.
        filter_query (str): The same filter as CQL, such as `costs.provider = 'aws'`. A request may send either spelling
            as `filter_`.
        created_at (datetime.datetime): When the saved filter was created.
        updated_at (datetime.datetime | None): When the saved filter last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    filter_: str
    filter_query: str
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        filter_ = self.filter_

        filter_query = self.filter_query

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
                "filter": filter_,
                "filterQuery": filter_query,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        filter_ = d.pop("filter")

        filter_query = d.pop("filterQuery")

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

        saved_filter = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            filter_=filter_,
            filter_query=filter_query,
            created_at=created_at,
            updated_at=updated_at,
        )

        return saved_filter
