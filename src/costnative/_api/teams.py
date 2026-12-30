"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_team_request import CreateTeamRequest
from ..models.set_team_member_request import SetTeamMemberRequest
from ..models.set_team_workspace_access_request import SetTeamWorkspaceAccessRequest
from ..models.team import Team
from ..models.team_member import TeamMember
from ..models.team_member_page import TeamMemberPage
from ..models.team_page import TeamPage
from ..models.team_report_defaults_request import TeamReportDefaultsRequest
from ..models.team_role import TeamRole
from ..models.team_visibility import TeamVisibility
from ..models.team_workspace_access import TeamWorkspaceAccess
from ..models.team_workspace_access_page import TeamWorkspaceAccessPage
from ..models.update_team_member_request import UpdateTeamMemberRequest
from ..models.update_team_report_defaults_request import UpdateTeamReportDefaultsRequest
from ..models.update_team_request import UpdateTeamRequest
from ..models.update_team_workspace_access_request import (
    UpdateTeamWorkspaceAccessRequest,
)
from ..models.workspace_access_level import WorkspaceAccessLevel
from ..types import UNSET, Unset

_CREATE: Operation[Team] = Operation(
    "teams.create",
    "POST",
    "/v1/teams",
    {201: Team.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation("teams.delete", "DELETE", "/v1/teams/{teamId}", {})
_GET: Operation[Team] = Operation(
    "teams.get", "GET", "/v1/teams/{teamId}", {200: Team.from_dict}, versioned=True
)
_GET_MEMBER: Operation[TeamMember] = Operation(
    "teams.get_member",
    "GET",
    "/v1/teams/{teamId}/members/{userId}",
    {200: TeamMember.from_dict},
)
_GET_WORKSPACE_ACCESS: Operation[TeamWorkspaceAccess] = Operation(
    "teams.get_workspace_access",
    "GET",
    "/v1/teams/{teamId}/workspaces/{workspaceId}",
    {200: TeamWorkspaceAccess.from_dict},
)
_LIST: Operation[TeamPage] = Operation(
    "teams.list", "GET", "/v1/teams", {200: TeamPage.from_dict}, largest_page=100
)
_LIST_MEMBERS: Operation[TeamMemberPage] = Operation(
    "teams.list_members",
    "GET",
    "/v1/teams/{teamId}/members",
    {200: TeamMemberPage.from_dict},
    largest_page=100,
)
_LIST_WORKSPACE_ACCESS: Operation[TeamWorkspaceAccessPage] = Operation(
    "teams.list_workspace_access",
    "GET",
    "/v1/teams/{teamId}/workspaces",
    {200: TeamWorkspaceAccessPage.from_dict},
    largest_page=100,
)
_REMOVE_MEMBER: Operation[None] = Operation(
    "teams.remove_member", "DELETE", "/v1/teams/{teamId}/members/{userId}", {}
)
_REMOVE_WORKSPACE_ACCESS: Operation[None] = Operation(
    "teams.remove_workspace_access",
    "DELETE",
    "/v1/teams/{teamId}/workspaces/{workspaceId}",
    {},
)
_SET_MEMBER: Operation[TeamMember] = Operation(
    "teams.set_member",
    "PUT",
    "/v1/teams/{teamId}/members/{userId}",
    {200: TeamMember.from_dict, 201: TeamMember.from_dict},
)
_SET_WORKSPACE_ACCESS: Operation[TeamWorkspaceAccess] = Operation(
    "teams.set_workspace_access",
    "PUT",
    "/v1/teams/{teamId}/workspaces/{workspaceId}",
    {200: TeamWorkspaceAccess.from_dict, 201: TeamWorkspaceAccess.from_dict},
)
_UPDATE: Operation[Team] = Operation(
    "teams.update", "PATCH", "/v1/teams/{teamId}", {200: Team.from_dict}, versioned=True
)
_UPDATE_MEMBER: Operation[TeamMember] = Operation(
    "teams.update_member",
    "PATCH",
    "/v1/teams/{teamId}/members/{userId}",
    {200: TeamMember.from_dict},
)
_UPDATE_WORKSPACE_ACCESS: Operation[TeamWorkspaceAccess] = Operation(
    "teams.update_workspace_access",
    "PATCH",
    "/v1/teams/{teamId}/workspaces/{workspaceId}",
    {200: TeamWorkspaceAccess.from_dict},
)


class TeamsResource(Resource):
    """The operations of ``client.teams``."""

    def create(
        self,
        *,
        name: str,
        description: None | str | Unset = UNSET,
        visibility: TeamVisibility | str | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Create team.

        Creates a team with no members and no workspace access, and optionally a description and a visibility.
        Team names are unique in the organization. Needs an organization token with `createTeam`.

        It sends `POST /v1/teams`.

        Args:
            name: The team's name. At most 200 characters.
            description: What the team is for, in the words of whoever keeps it. Spaces around it are removed,
                and an empty one is none. At most 500 characters.
            visibility: Who can see the team: `organization` for every member who may view the organization's
                members, or `members` for the team's own members and whoever manages teams. API tokens see
                every team. Left out, it is `organization`.
            anomaly_channel_ids: The notification channels that hear of anomalies in the team's segments,
                beside the workspace's own, for a segment that names none itself. Left out or an empty list,
                there is none. At most 20.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateTeamRequest(
                name=name,
                description=description,
                visibility=visibility,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        team_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete team.

        Deletes a team, its memberships and its workspace access. The Everyone team cannot be deleted. Needs
        an organization token with `deleteTeam`.

        It sends `DELETE /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(team_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        team_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Get team.

        Returns a team. Its members and its workspace access are lists of their own. Needs an organization
        token with `viewUsers`.

        It sends `GET /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(team_id,), timeout=timeout, response_info=response_info
        )

    def get_member(
        self,
        team_id: str,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Get team member.

        Returns one member of a team. Someone who is not on the team answers 404. Needs an organization token
        with `viewUsers`.

        It sends `GET /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def get_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Get team workspace access.

        Returns the access a team has to one workspace. A workspace the team has no access level on, or one
        the token cannot view, answers 404. Needs an organization token with `viewUsers` and `viewWorkspace`.

        It sends `GET /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Team, TeamPage]:
        """List teams.

        Returns the organization's teams by name, the Everyone team included. Needs an organization token with
        `viewUsers`.

        It sends `GET /v1/teams`.

        Args:
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST, {"search": search, "page": page, "limit": limit}, (), timeout
            ),
        )

    def list_members(
        self,
        team_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[TeamMember, TeamMemberPage]:
        """List team members.

        Returns the members of a team, by email address. The Everyone team holds every member of the
        organization. Needs an organization token with `viewUsers`.

        It sends `GET /v1/teams/{teamId}/members`.

        Args:
            team_id: The team's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_MEMBERS, {"page": page, "limit": limit}, (team_id,), timeout
            ),
        )

    def list_workspace_access(
        self,
        team_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[TeamWorkspaceAccess, TeamWorkspaceAccessPage]:
        """List team workspace access.

        Returns the workspaces a team has an access level on, of those the token can view, the oldest
        workspace first. Needs an organization token with `viewUsers` and `viewWorkspace`.

        It sends `GET /v1/teams/{teamId}/workspaces`.

        Args:
            team_id: The team's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_WORKSPACE_ACCESS,
                {"page": page, "limit": limit},
                (team_id,),
                timeout,
            ),
        )

    def remove_member(
        self,
        team_id: str,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove team member.

        Removes a member from a team. Nobody can be removed from the Everyone team. Needs an organization
        token with `manageTeam`.

        It sends `DELETE /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _REMOVE_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def remove_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove team workspace access.

        Removes a team's access level on a workspace. Needs an organization token with
        `manageWorkspaceAccess`.

        It sends `DELETE /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _REMOVE_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def set_member(
        self,
        team_id: str,
        user_id: str,
        *,
        role: TeamRole | str,
        is_team_manager: bool,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Set team member.

        Puts a member of the organization on a team with a role, as a manager of the team or not, or replaces
        the role and the flag of one who is on it. The same request again changes nothing. The Everyone team
        takes no members of its own, and a role above the member's role in the organization is refused with
        400, as is another role for a member whose role follows it (`follows_organization_role`). The answer
        leaves `email`, `first_name` and `last_name` null for a token without `viewUsers`. PATCH changes one
        field and keeps the other. 201 when the request put the member on the team, 200 when they were on it.
        Needs an organization token with `manageTeam`.

        It sends `PUT /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID, as `GET /v1/users` lists it.
            role: What the member may do in the team's workspaces: `viewer` or `editor`. It never goes above
                their role in the organization.
            is_team_manager: Whether the member manages the team: adds and removes its members and edits its
                settings, without a say in anyone's access to workspaces.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            json=SetTeamMemberRequest(
                role=role, is_team_manager=is_team_manager
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def set_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        access_level: WorkspaceAccessLevel | str,
        default_dashboard_id: None | str | Unset = UNSET,
        report_defaults: None
        | TeamReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Set team workspace access.

        Gives a team access to a workspace, or replaces the access it has: the level its members get, the
        dashboard they open after signing in, and the saved filter and cost basis their new reports open with.
        A default left out is cleared, except a default dashboard the token may not see. PATCH changes one and
        keeps the rest. A team whose level is noAccess takes no defaults, and the Everyone team has none. 201
        when the team had no access to the workspace before, 200 when it had some. Needs an organization token
        with `manageWorkspaceAccess` to set the team's access, `viewDashboards` too to change or clear its
        default dashboard, and `viewCostReports` too to change or clear its report defaults.

        It sends `PUT /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            access_level: What the team's members may do in the workspace: `noAccess`, `canView` or `canEdit`.
            default_dashboard_id: The dashboard of the workspace that the team's members open after signing
                in, unless they chose their own. Left out, the team has none, but one the token may not see
                stays.
            report_defaults: What new reports of the team's members open with in the workspace. Left out, the
                team has none.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            json=SetTeamWorkspaceAccessRequest(
                access_level=access_level,
                default_dashboard_id=default_dashboard_id,
                report_defaults=report_defaults,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        team_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        visibility: TeamVisibility | str | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Update team.

        Changes the fields the body names. A field left out keeps its value, a null description removes it and
        an empty anomalyChannelIds removes every channel. The Everyone team cannot be changed. The answer is
        the team as Get team returns it. Needs an organization token with `manageTeam`.

        It sends `PATCH /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            name: The team's name. Left out, it stays as it is. At most 200 characters.
            description: What the team is for, in the words of whoever keeps it. Spaces around it are removed.
                Empty or null, it is removed. Left out, it stays as it is. At most 500 characters.
            visibility: Who can see the team: `organization` for every member who may view the organization's
                members, or `members` for the team's own members and whoever manages teams. Left out, it stays
                as it is.
            anomaly_channel_ids: The notification channels that hear of anomalies in the team's segments,
                beside the workspace's own, for a segment that names none itself. An empty list removes them
                all. Left out, they stay as they are. At most 20.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(team_id,),
            json=UpdateTeamRequest(
                name=name,
                description=description,
                visibility=visibility,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def update_member(
        self,
        team_id: str,
        user_id: str,
        *,
        role: TeamRole | str | Unset = UNSET,
        is_team_manager: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Update team member.

        Changes the fields the body names: the member's role on the team, and whether they manage it. A field
        left out keeps its value, and null is refused. A role that follows the member's role in the
        organization (`follows_organization_role`) is taken as it is and refused with 400 otherwise, and so is
        one above it. The answer leaves `email`, `first_name` and `last_name` null for a token without
        `viewUsers`. Needs an organization token with `manageTeam`.

        It sends `PATCH /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            role: What the member may do in the team's workspaces: `viewer` or `editor`. It never goes above
                their role in the organization. Left out, it stays as it is.
            is_team_manager: Whether the member manages the team: adds and removes its members and edits its
                settings, without a say in anyone's access to workspaces. Left out, it stays as it is.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            json=UpdateTeamMemberRequest(
                role=role, is_team_manager=is_team_manager
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        access_level: WorkspaceAccessLevel | str | Unset = UNSET,
        default_dashboard_id: None | str | Unset = UNSET,
        report_defaults: None
        | Unset
        | UpdateTeamReportDefaultsRequest
        | Mapping[str, Any] = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Update team workspace access.

        Changes the fields the body names of the access a team has to a workspace: the level, the dashboard
        its members open after signing in, and the saved filter and cost basis their new reports open with. A
        field left out keeps its value, and a null default clears it. A team without access to the workspace
        answers 404, and PUT gives it one. A team whose level is noAccess takes no defaults, and the Everyone
        team has none. Needs an organization token with `manageWorkspaceAccess` to change the team's access,
        `viewDashboards` too to change its default dashboard, and `viewCostReports` too to change its report
        defaults.

        It sends `PATCH /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            access_level: What the team's members may do in the workspace: `noAccess`, `canView` or `canEdit`.
                Left out, it stays as it is.
            default_dashboard_id: The dashboard of the workspace that the team's members open after signing
                in, unless they chose their own. Null removes it, but one the token may not see stays. Left
                out, it stays as it is.
            report_defaults: What new reports of the team's members open with in the workspace. A part left
                out stays as it is. Null removes both parts.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            json=UpdateTeamWorkspaceAccessRequest(
                access_level=access_level,
                default_dashboard_id=default_dashboard_id,
                report_defaults=report_defaults,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncTeamsResource(AsyncResource):
    """The operations of ``client.teams``."""

    async def create(
        self,
        *,
        name: str,
        description: None | str | Unset = UNSET,
        visibility: TeamVisibility | str | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Create team.

        Creates a team with no members and no workspace access, and optionally a description and a visibility.
        Team names are unique in the organization. Needs an organization token with `createTeam`.

        It sends `POST /v1/teams`.

        Args:
            name: The team's name. At most 200 characters.
            description: What the team is for, in the words of whoever keeps it. Spaces around it are removed,
                and an empty one is none. At most 500 characters.
            visibility: Who can see the team: `organization` for every member who may view the organization's
                members, or `members` for the team's own members and whoever manages teams. API tokens see
                every team. Left out, it is `organization`.
            anomaly_channel_ids: The notification channels that hear of anomalies in the team's segments,
                beside the workspace's own, for a segment that names none itself. Left out or an empty list,
                there is none. At most 20.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateTeamRequest(
                name=name,
                description=description,
                visibility=visibility,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        team_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete team.

        Deletes a team, its memberships and its workspace access. The Everyone team cannot be deleted. Needs
        an organization token with `deleteTeam`.

        It sends `DELETE /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(team_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        team_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Get team.

        Returns a team. Its members and its workspace access are lists of their own. Needs an organization
        token with `viewUsers`.

        It sends `GET /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(team_id,), timeout=timeout, response_info=response_info
        )

    async def get_member(
        self,
        team_id: str,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Get team member.

        Returns one member of a team. Someone who is not on the team answers 404. Needs an organization token
        with `viewUsers`.

        It sends `GET /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Get team workspace access.

        Returns the access a team has to one workspace. A workspace the team has no access level on, or one
        the token cannot view, answers 404. Needs an organization token with `viewUsers` and `viewWorkspace`.

        It sends `GET /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Team, TeamPage]:
        """List teams.

        Returns the organization's teams by name, the Everyone team included. Needs an organization token with
        `viewUsers`.

        It sends `GET /v1/teams`.

        Args:
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST, {"search": search, "page": page, "limit": limit}, (), timeout
            ),
        )

    def list_members(
        self,
        team_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[TeamMember, TeamMemberPage]:
        """List team members.

        Returns the members of a team, by email address. The Everyone team holds every member of the
        organization. Needs an organization token with `viewUsers`.

        It sends `GET /v1/teams/{teamId}/members`.

        Args:
            team_id: The team's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_MEMBERS, {"page": page, "limit": limit}, (team_id,), timeout
            ),
        )

    def list_workspace_access(
        self,
        team_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[TeamWorkspaceAccess, TeamWorkspaceAccessPage]:
        """List team workspace access.

        Returns the workspaces a team has an access level on, of those the token can view, the oldest
        workspace first. Needs an organization token with `viewUsers` and `viewWorkspace`.

        It sends `GET /v1/teams/{teamId}/workspaces`.

        Args:
            team_id: The team's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_WORKSPACE_ACCESS,
                {"page": page, "limit": limit},
                (team_id,),
                timeout,
            ),
        )

    async def remove_member(
        self,
        team_id: str,
        user_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove team member.

        Removes a member from a team. Nobody can be removed from the Everyone team. Needs an organization
        token with `manageTeam`.

        It sends `DELETE /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _REMOVE_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def remove_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove team workspace access.

        Removes a team's access level on a workspace. Needs an organization token with
        `manageWorkspaceAccess`.

        It sends `DELETE /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _REMOVE_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_member(
        self,
        team_id: str,
        user_id: str,
        *,
        role: TeamRole | str,
        is_team_manager: bool,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Set team member.

        Puts a member of the organization on a team with a role, as a manager of the team or not, or replaces
        the role and the flag of one who is on it. The same request again changes nothing. The Everyone team
        takes no members of its own, and a role above the member's role in the organization is refused with
        400, as is another role for a member whose role follows it (`follows_organization_role`). The answer
        leaves `email`, `first_name` and `last_name` null for a token without `viewUsers`. PATCH changes one
        field and keeps the other. 201 when the request put the member on the team, 200 when they were on it.
        Needs an organization token with `manageTeam`.

        It sends `PUT /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID, as `GET /v1/users` lists it.
            role: What the member may do in the team's workspaces: `viewer` or `editor`. It never goes above
                their role in the organization.
            is_team_manager: Whether the member manages the team: adds and removes its members and edits its
                settings, without a say in anyone's access to workspaces.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            json=SetTeamMemberRequest(
                role=role, is_team_manager=is_team_manager
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        access_level: WorkspaceAccessLevel | str,
        default_dashboard_id: None | str | Unset = UNSET,
        report_defaults: None
        | TeamReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Set team workspace access.

        Gives a team access to a workspace, or replaces the access it has: the level its members get, the
        dashboard they open after signing in, and the saved filter and cost basis their new reports open with.
        A default left out is cleared, except a default dashboard the token may not see. PATCH changes one and
        keeps the rest. A team whose level is noAccess takes no defaults, and the Everyone team has none. 201
        when the team had no access to the workspace before, 200 when it had some. Needs an organization token
        with `manageWorkspaceAccess` to set the team's access, `viewDashboards` too to change or clear its
        default dashboard, and `viewCostReports` too to change or clear its report defaults.

        It sends `PUT /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            access_level: What the team's members may do in the workspace: `noAccess`, `canView` or `canEdit`.
            default_dashboard_id: The dashboard of the workspace that the team's members open after signing
                in, unless they chose their own. Left out, the team has none, but one the token may not see
                stays.
            report_defaults: What new reports of the team's members open with in the workspace. Left out, the
                team has none.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            json=SetTeamWorkspaceAccessRequest(
                access_level=access_level,
                default_dashboard_id=default_dashboard_id,
                report_defaults=report_defaults,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        team_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        visibility: TeamVisibility | str | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Team:
        """Update team.

        Changes the fields the body names. A field left out keeps its value, a null description removes it and
        an empty anomalyChannelIds removes every channel. The Everyone team cannot be changed. The answer is
        the team as Get team returns it. Needs an organization token with `manageTeam`.

        It sends `PATCH /v1/teams/{teamId}`.

        Args:
            team_id: The team's ID.
            name: The team's name. Left out, it stays as it is. At most 200 characters.
            description: What the team is for, in the words of whoever keeps it. Spaces around it are removed.
                Empty or null, it is removed. Left out, it stays as it is. At most 500 characters.
            visibility: Who can see the team: `organization` for every member who may view the organization's
                members, or `members` for the team's own members and whoever manages teams. Left out, it stays
                as it is.
            anomaly_channel_ids: The notification channels that hear of anomalies in the team's segments,
                beside the workspace's own, for a segment that names none itself. An empty list removes them
                all. Left out, they stay as they are. At most 20.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(team_id,),
            json=UpdateTeamRequest(
                name=name,
                description=description,
                visibility=visibility,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def update_member(
        self,
        team_id: str,
        user_id: str,
        *,
        role: TeamRole | str | Unset = UNSET,
        is_team_manager: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamMember:
        """Update team member.

        Changes the fields the body names: the member's role on the team, and whether they manage it. A field
        left out keeps its value, and null is refused. A role that follows the member's role in the
        organization (`follows_organization_role`) is taken as it is and refused with 400 otherwise, and so is
        one above it. The answer leaves `email`, `first_name` and `last_name` null for a token without
        `viewUsers`. Needs an organization token with `manageTeam`.

        It sends `PATCH /v1/teams/{teamId}/members/{userId}`.

        Args:
            team_id: The team's ID.
            user_id: The member's ID.
            role: What the member may do in the team's workspaces: `viewer` or `editor`. It never goes above
                their role in the organization. Left out, it stays as it is.
            is_team_manager: Whether the member manages the team: adds and removes its members and edits its
                settings, without a say in anyone's access to workspaces. Left out, it stays as it is.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE_MEMBER,
            ids=(
                team_id,
                user_id,
            ),
            json=UpdateTeamMemberRequest(
                role=role, is_team_manager=is_team_manager
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update_workspace_access(
        self,
        team_id: str,
        workspace_id: str,
        *,
        access_level: WorkspaceAccessLevel | str | Unset = UNSET,
        default_dashboard_id: None | str | Unset = UNSET,
        report_defaults: None
        | Unset
        | UpdateTeamReportDefaultsRequest
        | Mapping[str, Any] = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TeamWorkspaceAccess:
        """Update team workspace access.

        Changes the fields the body names of the access a team has to a workspace: the level, the dashboard
        its members open after signing in, and the saved filter and cost basis their new reports open with. A
        field left out keeps its value, and a null default clears it. A team without access to the workspace
        answers 404, and PUT gives it one. A team whose level is noAccess takes no defaults, and the Everyone
        team has none. Needs an organization token with `manageWorkspaceAccess` to change the team's access,
        `viewDashboards` too to change its default dashboard, and `viewCostReports` too to change its report
        defaults.

        It sends `PATCH /v1/teams/{teamId}/workspaces/{workspaceId}`.

        Args:
            team_id: The team's ID.
            workspace_id: The workspace's ID.
            access_level: What the team's members may do in the workspace: `noAccess`, `canView` or `canEdit`.
                Left out, it stays as it is.
            default_dashboard_id: The dashboard of the workspace that the team's members open after signing
                in, unless they chose their own. Null removes it, but one the token may not see stays. Left
                out, it stays as it is.
            report_defaults: What new reports of the team's members open with in the workspace. A part left
                out stays as it is. Null removes both parts.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE_WORKSPACE_ACCESS,
            ids=(
                team_id,
                workspace_id,
            ),
            json=UpdateTeamWorkspaceAccessRequest(
                access_level=access_level,
                default_dashboard_id=default_dashboard_id,
                report_defaults=report_defaults,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
