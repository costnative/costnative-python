from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.day_of_week import DayOfWeek
from ..models.report_schedule_frequency import ReportScheduleFrequency
from ..models.week_of_month import WeekOfMonth

if TYPE_CHECKING:
    from ..models.report_schedule_block import ReportScheduleBlock


T = TypeVar("T", bound="ReportSchedule")


@_attrs_define
class ReportSchedule:
    """
    Attributes:
        id (str): The report schedule's ID.
        workspace_id (str): The workspace the report schedule is in.
        cost_report_id (None | str): The cost report it sends. Null when it sends a dashboard.
        dashboard_id (None | str): The dashboard it sends. Null when it sends a cost report.
        name (str): The report schedule's name.
        frequency (ReportScheduleFrequency | str): How often it is sent: `daily`, `weekdays` (Monday to Friday),
            `weekly`, `monthly`, or `onDemand` for only when someone asks.
        delivery_hour (int): The hour of the day it is sent at, in `time_zone`.
        time_zone (str): The IANA time zone the schedule runs in, such as `Europe/Berlin`.
        channel_ids (list[str]): The notification channels it is sent to.
        is_enabled (bool): Whether the report schedule is on. While it is off, no delivery is planned.
        last_sent_at (datetime.datetime | None): When a scheduled send was last delivered. A send someone asked for does
            not count. Null before the first.
        next_scheduled_at (datetime.datetime | None): When it is sent next. Null while it is off or `onDemand`.
        created_at (datetime.datetime): When the report schedule was created.
        updated_at (datetime.datetime | None): When the report schedule last changed. A delivery counts as a change.
            Null before the first change.
        day_of_week (DayOfWeek | str | None): The weekday a `weekly` schedule is sent on, or a `monthly` one together
            with `week_of_month`. Null for every other schedule.
        day_of_month (int | None): The day of the month a `monthly` schedule is sent on. Null for one that goes by
            `week_of_month`, and for every other schedule.
        week_of_month (None | WeekOfMonth | str): The week of the month a `monthly` schedule is sent in, on
            `day_of_week`: `first`, `second`, `third`, `fourth` or `last`. Null for one that goes by `day_of_month`, and for
            every other schedule.
        blocks (list[ReportScheduleBlock]): The message's sections, in order. Empty for the standard message and for a
            dashboard.
        send_requested_at (datetime.datetime | None): When someone asked for a send that has not gone out yet. It goes
            out within five minutes. Null when none is waiting.
    """

    id: str
    workspace_id: str
    cost_report_id: None | str
    dashboard_id: None | str
    name: str
    frequency: ReportScheduleFrequency | str
    delivery_hour: int
    time_zone: str
    channel_ids: list[str]
    is_enabled: bool
    last_sent_at: datetime.datetime | None
    next_scheduled_at: datetime.datetime | None
    created_at: datetime.datetime
    updated_at: datetime.datetime | None
    day_of_week: DayOfWeek | str | None
    day_of_month: int | None
    week_of_month: None | WeekOfMonth | str
    blocks: list[ReportScheduleBlock]
    send_requested_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        cost_report_id: None | str
        cost_report_id = self.cost_report_id

        dashboard_id: None | str
        dashboard_id = self.dashboard_id

        name = self.name

        frequency = self.frequency

        delivery_hour = self.delivery_hour

        time_zone = self.time_zone

        channel_ids = self.channel_ids

        is_enabled = self.is_enabled

        last_sent_at: None | str
        if isinstance(self.last_sent_at, datetime.datetime):
            last_sent_at = sent_instant("last_sent_at", self.last_sent_at)

        else:
            last_sent_at = self.last_sent_at

        next_scheduled_at: None | str
        if isinstance(self.next_scheduled_at, datetime.datetime):
            next_scheduled_at = sent_instant(
                "next_scheduled_at", self.next_scheduled_at
            )

        else:
            next_scheduled_at = self.next_scheduled_at

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        day_of_week: None | str
        day_of_week = self.day_of_week

        day_of_month: int | None
        day_of_month = self.day_of_month

        week_of_month: None | str
        week_of_month = self.week_of_month

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = sent_object("blocks_item_data", blocks_item_data)

            blocks.append(blocks_item)

        send_requested_at: None | str
        if isinstance(self.send_requested_at, datetime.datetime):
            send_requested_at = sent_instant(
                "send_requested_at", self.send_requested_at
            )

        else:
            send_requested_at = self.send_requested_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "costReportId": cost_report_id,
                "dashboardId": dashboard_id,
                "name": name,
                "frequency": frequency,
                "deliveryHour": delivery_hour,
                "timeZone": time_zone,
                "channelIds": channel_ids,
                "isEnabled": is_enabled,
                "lastSentAt": last_sent_at,
                "nextScheduledAt": next_scheduled_at,
                "createdAt": created_at,
                "updatedAt": updated_at,
                "dayOfWeek": day_of_week,
                "dayOfMonth": day_of_month,
                "weekOfMonth": week_of_month,
                "blocks": blocks,
                "sendRequestedAt": send_requested_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_schedule_block import ReportScheduleBlock

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        def _parse_cost_report_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId"))

        def _parse_dashboard_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        dashboard_id = _parse_dashboard_id(d.pop("dashboardId"))

        name = d.pop("name")

        frequency = d.pop("frequency")

        delivery_hour = d.pop("deliveryHour")

        time_zone = d.pop("timeZone")

        channel_ids = cast(list[str], d.pop("channelIds"))

        is_enabled = d.pop("isEnabled")

        def _parse_last_sent_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_sent_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_sent_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_sent_at = _parse_last_sent_at(d.pop("lastSentAt"))

        def _parse_next_scheduled_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_scheduled_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_scheduled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_scheduled_at = _parse_next_scheduled_at(d.pop("nextScheduledAt"))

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

        def _parse_day_of_week(data: object) -> DayOfWeek | str | None:
            if data is None:
                return data
            return cast(DayOfWeek | str | None, data)

        day_of_week = _parse_day_of_week(d.pop("dayOfWeek"))

        def _parse_day_of_month(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        day_of_month = _parse_day_of_month(d.pop("dayOfMonth"))

        def _parse_week_of_month(data: object) -> None | WeekOfMonth | str:
            if data is None:
                return data
            return cast(None | WeekOfMonth | str, data)

        week_of_month = _parse_week_of_month(d.pop("weekOfMonth"))

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = ReportScheduleBlock.from_dict(blocks_item_data)

            blocks.append(blocks_item)

        def _parse_send_requested_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                send_requested_at_type_0 = datetime.datetime.fromisoformat(data)

                return send_requested_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        send_requested_at = _parse_send_requested_at(d.pop("sendRequestedAt"))

        report_schedule = cls(
            id=id,
            workspace_id=workspace_id,
            cost_report_id=cost_report_id,
            dashboard_id=dashboard_id,
            name=name,
            frequency=frequency,
            delivery_hour=delivery_hour,
            time_zone=time_zone,
            channel_ids=channel_ids,
            is_enabled=is_enabled,
            last_sent_at=last_sent_at,
            next_scheduled_at=next_scheduled_at,
            created_at=created_at,
            updated_at=updated_at,
            day_of_week=day_of_week,
            day_of_month=day_of_month,
            week_of_month=week_of_month,
            blocks=blocks,
            send_requested_at=send_requested_at,
        )

        return report_schedule
