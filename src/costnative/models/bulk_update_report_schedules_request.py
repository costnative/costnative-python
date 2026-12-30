from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="BulkUpdateReportSchedulesRequest")


@_attrs_define
class BulkUpdateReportSchedulesRequest:
    """
    Attributes:
        workspace_id (str): The workspace the report schedules are in.
        report_schedule_ids (list[str]): The report schedules to change. When one of them is not found, none changes.
            From 1 to 100.
        is_enabled (bool | Unset): Whether the report schedules are on. While one is off, no delivery of it is planned.
            Left out, each stays as it is.
        channel_ids (list[str] | Unset): The email, Slack or Teams notification channels every report schedule is sent
            to, in place of its current ones. Left out, each keeps its own. 1 to 20.
    """

    workspace_id: str
    report_schedule_ids: list[str]
    is_enabled: bool | Unset = UNSET
    channel_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        report_schedule_ids = self.report_schedule_ids

        is_enabled = self.is_enabled

        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "reportScheduleIds": report_schedule_ids,
            }
        )
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        report_schedule_ids = cast(list[str], d.pop("reportScheduleIds"))

        is_enabled = d.pop("isEnabled", UNSET)

        channel_ids = cast(list[str], d.pop("channelIds", UNSET))

        bulk_update_report_schedules_request = cls(
            workspace_id=workspace_id,
            report_schedule_ids=report_schedule_ids,
            is_enabled=is_enabled,
            channel_ids=channel_ids,
        )

        return bulk_update_report_schedules_request
