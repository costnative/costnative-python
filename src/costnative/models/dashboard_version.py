from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant

T = TypeVar("T", bound="DashboardVersion")


@_attrs_define
class DashboardVersion:
    """
    Attributes:
        id (str): The version's ID.
        name (None | str): The name someone gave the version. Null when it has none.
        author_name (None | str): The name of whoever made the version's changes. Null when it is not known or their
            account is gone.
        created_at (datetime.datetime): When the version's first change was made.
        updated_at (datetime.datetime | None): When a later change was last folded into the version. Null when it holds
            its first alone.
        dashboard_name (str): The dashboard's name in this version.
        widget_count (int): How many widgets the dashboard has in this version.
    """

    id: str
    name: None | str
    author_name: None | str
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    dashboard_name: str
    widget_count: int

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name: None | str
        name = self.name

        author_name: None | str
        author_name = self.author_name

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        dashboard_name = self.dashboard_name

        widget_count = self.widget_count

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "authorName": author_name,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "dashboardName": dashboard_name,
                "widgetCount": widget_count,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_author_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        author_name = _parse_author_name(d.pop("authorName"))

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

        dashboard_name = d.pop("dashboardName")

        widget_count = d.pop("widgetCount")

        dashboard_version = cls(
            id=id,
            name=name,
            author_name=author_name,
            created_at=created_at,
            updated_at=updated_at,
            dashboard_name=dashboard_name,
            widget_count=widget_count,
        )

        return dashboard_version
