from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="CreateSavedFilterRequest")


@_attrs_define
class CreateSavedFilterRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the saved filter in.
        name (str): The saved filter's name. At most 200 characters.
        filter_ (str): Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter document.
    """

    workspace_id: str
    name: str
    filter_: str

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "filter": filter_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        filter_ = d.pop("filter")

        create_saved_filter_request = cls(
            workspace_id=workspace_id,
            name=name,
            filter_=filter_,
        )

        return create_saved_filter_request
