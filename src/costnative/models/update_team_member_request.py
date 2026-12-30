from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.team_role import TeamRole
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamMemberRequest")


@_attrs_define
class UpdateTeamMemberRequest:
    """
    Attributes:
        role (TeamRole | str | Unset): What the member may do in the team's workspaces: `viewer` or `editor`. It never
            goes above their role in the organization. Left out, it stays as it is.
        is_team_manager (bool | Unset): Whether the member manages the team: adds and removes its members and edits its
            settings, without a say in anyone's access to workspaces. Left out, it stays as it is.
    """

    role: TeamRole | str | Unset = UNSET
    is_team_manager: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        role = self.role

        is_team_manager = self.is_team_manager

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if role is not UNSET:
            field_dict["role"] = role
        if is_team_manager is not UNSET:
            field_dict["isTeamManager"] = is_team_manager

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        role = d.pop("role", UNSET)

        is_team_manager = d.pop("isTeamManager", UNSET)

        update_team_member_request = cls(
            role=role,
            is_team_manager=is_team_manager,
        )

        return update_team_member_request
