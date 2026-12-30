from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant

T = TypeVar("T", bound="Folder")


@_attrs_define
class Folder:
    """
    Attributes:
        id (str): The folder's ID.
        workspace_id (str): The workspace the folder is in.
        name (str): The folder's name.
        parent_folder_id (None | str): The folder that holds it. Null when it is at the top of the workspace.
        cost_report_count (int): How many cost reports are directly in the folder.
        dashboard_count (int): How many dashboards are directly in the folder.
        saved_filter_id (None | str): The saved filter the cost reports in it and in the folders below are read through,
            on top of their own filters. Null when there is none.
        is_restricted (bool): Whether only those the folder is shared with, the organization's Owners and its service
            tokens can open it and everything in it.
        created_at (datetime.datetime): When the folder was created.
        updated_at (datetime.datetime | None): When the folder last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    parent_folder_id: None | str
    cost_report_count: int
    dashboard_count: int
    saved_filter_id: None | str
    is_restricted: bool
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        parent_folder_id: None | str
        parent_folder_id = self.parent_folder_id

        cost_report_count = self.cost_report_count

        dashboard_count = self.dashboard_count

        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        is_restricted = self.is_restricted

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
                "parentFolderId": parent_folder_id,
                "costReportCount": cost_report_count,
                "dashboardCount": dashboard_count,
                "savedFilterId": saved_filter_id,
                "isRestricted": is_restricted,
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

        def _parse_parent_folder_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        parent_folder_id = _parse_parent_folder_id(d.pop("parentFolderId"))

        cost_report_count = d.pop("costReportCount")

        dashboard_count = d.pop("dashboardCount")

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        is_restricted = d.pop("isRestricted")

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

        folder = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            parent_folder_id=parent_folder_id,
            cost_report_count=cost_report_count,
            dashboard_count=dashboard_count,
            saved_filter_id=saved_filter_id,
            is_restricted=is_restricted,
            created_at=created_at,
            updated_at=updated_at,
        )

        return folder
