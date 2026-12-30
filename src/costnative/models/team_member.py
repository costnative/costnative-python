from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.team_role import TeamRole

T = TypeVar("T", bound="TeamMember")


@_attrs_define
class TeamMember:
    """
    Attributes:
        user_id (str): The member's ID.
        email (None | str): The member's email address. Null in the answer to a change by a token without viewUsers.
        first_name (None | str): The member's first name. Null in the answer to a change by a token without viewUsers.
        last_name (None | str): The member's last name. Null in the answer to a change by a token without viewUsers.
        role (TeamRole | str): What the member may do in the team's workspaces: `viewer` or `editor`. It never goes
            above their role in the organization.
        follows_organization_role (bool): Whether `role` follows the member's role in the organization and cannot be
            set, as in the Everyone team and for a member an SSO group maps to the team.
        is_team_manager (bool): Whether the member manages the team: adds and removes its members and edits its
            settings, without a say in anyone's access to workspaces.
        joined_at (datetime.datetime): When the member was added to the team.
    """

    user_id: str
    email: None | str
    first_name: None | str
    last_name: None | str
    role: TeamRole | str
    follows_organization_role: bool
    is_team_manager: bool
    joined_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        user_id = self.user_id

        email: None | str
        email = self.email

        first_name: None | str
        first_name = self.first_name

        last_name: None | str
        last_name = self.last_name

        role = self.role

        follows_organization_role = self.follows_organization_role

        is_team_manager = self.is_team_manager

        joined_at = sent_instant("joined_at", self.joined_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "userId": user_id,
                "email": email,
                "firstName": first_name,
                "lastName": last_name,
                "role": role,
                "followsOrganizationRole": follows_organization_role,
                "isTeamManager": is_team_manager,
                "joinedAt": joined_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        user_id = d.pop("userId")

        def _parse_email(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        email = _parse_email(d.pop("email"))

        def _parse_first_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        first_name = _parse_first_name(d.pop("firstName"))

        def _parse_last_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_name = _parse_last_name(d.pop("lastName"))

        role = d.pop("role")

        follows_organization_role = d.pop("followsOrganizationRole")

        is_team_manager = d.pop("isTeamManager")

        joined_at = datetime.datetime.fromisoformat(d.pop("joinedAt"))

        team_member = cls(
            user_id=user_id,
            email=email,
            first_name=first_name,
            last_name=last_name,
            role=role,
            follows_organization_role=follows_organization_role,
            is_team_manager=is_team_manager,
            joined_at=joined_at,
        )

        return team_member
