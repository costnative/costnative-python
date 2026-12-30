from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.team_role import TeamRole

T = TypeVar("T", bound="SetTeamMemberRequest")


@_attrs_define
class SetTeamMemberRequest:
    """
    Attributes:
        role (TeamRole | str): What the member may do in the team's workspaces: `viewer` or `editor`. It never goes
            above their role in the organization.
        is_team_manager (bool): Whether the member manages the team: adds and removes its members and edits its
            settings, without a say in anyone's access to workspaces.
    """

    role: TeamRole | str
    is_team_manager: bool

    def to_dict(self) -> dict[str, Any]:
        role = self.role

        is_team_manager = self.is_team_manager

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "role": role,
                "isTeamManager": is_team_manager,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        role = d.pop("role")

        is_team_manager = d.pop("isTeamManager")

        set_team_member_request = cls(
            role=role,
            is_team_manager=is_team_manager,
        )

        return set_team_member_request
