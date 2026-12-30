from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.workspace_access_level import WorkspaceAccessLevel
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.team_report_defaults_request import TeamReportDefaultsRequest


T = TypeVar("T", bound="SetTeamWorkspaceAccessRequest")


@_attrs_define
class SetTeamWorkspaceAccessRequest:
    """
    Attributes:
        access_level (WorkspaceAccessLevel | str): What the team's members may do in the workspace: `noAccess`,
            `canView` or `canEdit`.
        default_dashboard_id (None | str | Unset): The dashboard of the workspace that the team's members open after
            signing in, unless they chose their own. Left out, the team has none, but one the token may not see stays.
        report_defaults (None | TeamReportDefaultsRequest | Unset): What new reports of the team's members open with in
            the workspace. Left out, the team has none.
    """

    access_level: WorkspaceAccessLevel | str
    default_dashboard_id: None | str | Unset = UNSET
    report_defaults: None | TeamReportDefaultsRequest | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.team_report_defaults_request import TeamReportDefaultsRequest

        access_level = self.access_level

        default_dashboard_id: None | str | Unset
        if isinstance(self.default_dashboard_id, Unset):
            default_dashboard_id = UNSET
        else:
            default_dashboard_id = self.default_dashboard_id

        report_defaults: dict[str, Any] | None | Unset
        if isinstance(self.report_defaults, Unset):
            report_defaults = UNSET
        elif isinstance(self.report_defaults, (TeamReportDefaultsRequest, Mapping)):
            report_defaults = sent_object("report_defaults", self.report_defaults)

        else:
            report_defaults = self.report_defaults

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "accessLevel": access_level,
            }
        )
        if default_dashboard_id is not UNSET:
            field_dict["defaultDashboardId"] = default_dashboard_id
        if report_defaults is not UNSET:
            field_dict["reportDefaults"] = report_defaults

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.team_report_defaults_request import TeamReportDefaultsRequest

        d = dict(src_dict)
        access_level = d.pop("accessLevel")

        def _parse_default_dashboard_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        default_dashboard_id = _parse_default_dashboard_id(
            d.pop("defaultDashboardId", UNSET)
        )

        def _parse_report_defaults(
            data: object,
        ) -> None | TeamReportDefaultsRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                report_defaults_type_0 = TeamReportDefaultsRequest.from_dict(data)

                return report_defaults_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamReportDefaultsRequest | Unset, data)

        report_defaults = _parse_report_defaults(d.pop("reportDefaults", UNSET))

        set_team_workspace_access_request = cls(
            access_level=access_level,
            default_dashboard_id=default_dashboard_id,
            report_defaults=report_defaults,
        )

        return set_team_workspace_access_request
