from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.workspace_access_level import WorkspaceAccessLevel

if TYPE_CHECKING:
    from ..models.team_report_defaults import TeamReportDefaults


T = TypeVar("T", bound="TeamWorkspaceAccess")


@_attrs_define
class TeamWorkspaceAccess:
    """
    Attributes:
        workspace_id (str): The workspace the access is to.
        workspace_name (str): The workspace's name.
        access_level (WorkspaceAccessLevel | str): What the team's members may do in the workspace: `noAccess`,
            `canView` or `canEdit`.
        default_dashboard_id (None | str): The dashboard of the workspace that the team's members open after signing in,
            unless they chose their own. Null when there is none, or when the token may not see it.
        report_defaults (TeamReportDefaults): What new reports of the team's members open with in the workspace.
    """

    workspace_id: str
    workspace_name: str
    access_level: WorkspaceAccessLevel | str
    default_dashboard_id: None | str
    report_defaults: TeamReportDefaults

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        workspace_name = self.workspace_name

        access_level = self.access_level

        default_dashboard_id: None | str
        default_dashboard_id = self.default_dashboard_id

        report_defaults = sent_object("report_defaults", self.report_defaults)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "workspaceName": workspace_name,
                "accessLevel": access_level,
                "defaultDashboardId": default_dashboard_id,
                "reportDefaults": report_defaults,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_report_defaults import TeamReportDefaults

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        workspace_name = d.pop("workspaceName")

        access_level = d.pop("accessLevel")

        def _parse_default_dashboard_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        default_dashboard_id = _parse_default_dashboard_id(d.pop("defaultDashboardId"))

        report_defaults = TeamReportDefaults.from_dict(d.pop("reportDefaults"))

        team_workspace_access = cls(
            workspace_id=workspace_id,
            workspace_name=workspace_name,
            access_level=access_level,
            default_dashboard_id=default_dashboard_id,
            report_defaults=report_defaults,
        )

        return team_workspace_access
