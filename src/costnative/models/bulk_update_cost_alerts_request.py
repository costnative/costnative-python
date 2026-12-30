from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_alert_severity import CostAlertSeverity
from ..types import UNSET, Unset

T = TypeVar("T", bound="BulkUpdateCostAlertsRequest")


@_attrs_define
class BulkUpdateCostAlertsRequest:
    """
    Attributes:
        workspace_id (str): The workspace the cost alerts are in.
        cost_alert_ids (list[str]): The cost alerts to change. When one of them is not found, none changes. From 1 to
            100.
        is_enabled (bool | Unset): Whether the alerts are on. `false` pauses them until they are resumed, `true` resumes
            those that are paused. Left out, each stays as it is.
        is_archived (bool | Unset): Whether the alerts are archived. An archived alert keeps its firings and is never
            checked. `false` brings the archived ones back and resumes them, unless `is_enabled` is `false` as well. Left
            out, each stays as it is.
        severity (CostAlertSeverity | str | Unset): How urgent the alerts are: `info`, `warning` or `critical`. Left
            out, each stays as it is.
        channel_ids (list[str] | Unset): The notification channels every alert is sent to, in place of its current ones.
            An empty list removes them all. Left out, each keeps its own. At most 20.
    """

    workspace_id: str
    cost_alert_ids: list[str]
    is_enabled: bool | Unset = UNSET
    is_archived: bool | Unset = UNSET
    severity: CostAlertSeverity | str | Unset = UNSET
    channel_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        cost_alert_ids = self.cost_alert_ids

        is_enabled = self.is_enabled

        is_archived = self.is_archived

        severity = self.severity

        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "costAlertIds": cost_alert_ids,
            }
        )
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if is_archived is not UNSET:
            field_dict["isArchived"] = is_archived
        if severity is not UNSET:
            field_dict["severity"] = severity
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        cost_alert_ids = cast(list[str], d.pop("costAlertIds"))

        is_enabled = d.pop("isEnabled", UNSET)

        is_archived = d.pop("isArchived", UNSET)

        severity = d.pop("severity", UNSET)

        channel_ids = cast(list[str], d.pop("channelIds", UNSET))

        bulk_update_cost_alerts_request = cls(
            workspace_id=workspace_id,
            cost_alert_ids=cost_alert_ids,
            is_enabled=is_enabled,
            is_archived=is_archived,
            severity=severity,
            channel_ids=channel_ids,
        )

        return bulk_update_cost_alerts_request
