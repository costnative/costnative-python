from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.day_of_week import DayOfWeek
from ..models.report_schedule_frequency import ReportScheduleFrequency
from ..models.week_of_month import WeekOfMonth
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_schedule_block_request import ReportScheduleBlockRequest


T = TypeVar("T", bound="CreateReportScheduleRequest")


@_attrs_define
class CreateReportScheduleRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the report schedule in.
        name (str): The report schedule's name. At most 200 characters.
        frequency (ReportScheduleFrequency | str): How often it is sent: `daily`, `weekdays` (Monday to Friday),
            `weekly`, `monthly`, or `onDemand` for only when someone asks.
        channel_ids (list[str]): The email, Slack or Teams notification channels it is sent to. 1 to 20.
        cost_report_id (None | str | Unset): The cost report to send. Give this or `dashboard_id`, not both.
        dashboard_id (None | str | Unset): The dashboard to send, as each widget's figure and a link to the dashboard.
            Give this or `cost_report_id`, not both.
        delivery_hour (int | Unset): The hour of the day it is sent at, in `time_zone`. Left out, it is `9`. From 0 to
            23. Default: 9.
        time_zone (None | str | Unset): The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it
            is the workspace's.
        day_of_week (DayOfWeek | str | None | Unset): The weekday a `weekly` schedule is sent on, or a `monthly` one
            together with `week_of_month`. Left out, a `weekly` one is sent on `monday`.
        day_of_month (int | None | Unset): The day of the month a `monthly` schedule is sent on. Left out with no
            `week_of_month`, it is the first. From 1 to 28.
        week_of_month (None | Unset | WeekOfMonth | str): The week of the month a `monthly` schedule is sent in, on
            `day_of_week`: `first`, `second`, `third`, `fourth` or `last`. Refused beside `day_of_month`.
        blocks (list[ReportScheduleBlockRequest] | None | Unset): The message's sections, in order. Left out or empty,
            it is the standard message. Refused for a dashboard. At most 10, of which at most 3 are `changes`.
        is_enabled (bool | Unset): Whether the report schedule is on. While it is off, no delivery is planned. Left out,
            it is `true`. Default: True.
    """

    workspace_id: str
    name: str
    frequency: ReportScheduleFrequency | str
    channel_ids: list[str]
    cost_report_id: None | str | Unset = UNSET
    dashboard_id: None | str | Unset = UNSET
    delivery_hour: int | Unset = 9
    time_zone: None | str | Unset = UNSET
    day_of_week: DayOfWeek | str | None | Unset = UNSET
    day_of_month: int | None | Unset = UNSET
    week_of_month: None | Unset | WeekOfMonth | str = UNSET
    blocks: list[ReportScheduleBlockRequest] | None | Unset = UNSET
    is_enabled: bool | Unset = True

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        frequency = self.frequency

        channel_ids = self.channel_ids

        cost_report_id: None | str | Unset
        if isinstance(self.cost_report_id, Unset):
            cost_report_id = UNSET
        else:
            cost_report_id = self.cost_report_id

        dashboard_id: None | str | Unset
        if isinstance(self.dashboard_id, Unset):
            dashboard_id = UNSET
        else:
            dashboard_id = self.dashboard_id

        delivery_hour = self.delivery_hour

        time_zone: None | str | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        day_of_week: None | str | Unset
        if isinstance(self.day_of_week, Unset):
            day_of_week = UNSET
        else:
            day_of_week = self.day_of_week

        day_of_month: int | None | Unset
        if isinstance(self.day_of_month, Unset):
            day_of_month = UNSET
        else:
            day_of_month = self.day_of_month

        week_of_month: None | str | Unset
        if isinstance(self.week_of_month, Unset):
            week_of_month = UNSET
        else:
            week_of_month = self.week_of_month

        blocks: list[dict[str, Any]] | None | Unset
        if isinstance(self.blocks, Unset):
            blocks = UNSET
        elif isinstance(self.blocks, list):
            blocks = []
            for blocks_type_0_item_data in self.blocks:
                blocks_type_0_item = sent_object(
                    "blocks_type_0_item_data", blocks_type_0_item_data
                )

                blocks.append(blocks_type_0_item)

        else:
            blocks = self.blocks

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "frequency": frequency,
                "channelIds": channel_ids,
            }
        )
        if cost_report_id is not UNSET:
            field_dict["costReportId"] = cost_report_id
        if dashboard_id is not UNSET:
            field_dict["dashboardId"] = dashboard_id
        if delivery_hour is not UNSET:
            field_dict["deliveryHour"] = delivery_hour
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if day_of_week is not UNSET:
            field_dict["dayOfWeek"] = day_of_week
        if day_of_month is not UNSET:
            field_dict["dayOfMonth"] = day_of_month
        if week_of_month is not UNSET:
            field_dict["weekOfMonth"] = week_of_month
        if blocks is not UNSET:
            field_dict["blocks"] = blocks
        if is_enabled is not UNSET:
            field_dict["isEnabled"] = is_enabled

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_schedule_block_request import ReportScheduleBlockRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        frequency = d.pop("frequency")

        channel_ids = cast(list[str], d.pop("channelIds"))

        def _parse_cost_report_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_report_id = _parse_cost_report_id(d.pop("costReportId", UNSET))

        def _parse_dashboard_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        dashboard_id = _parse_dashboard_id(d.pop("dashboardId", UNSET))

        delivery_hour = d.pop("deliveryHour", UNSET)

        def _parse_time_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_day_of_week(data: object) -> DayOfWeek | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(DayOfWeek | str | None | Unset, data)

        day_of_week = _parse_day_of_week(d.pop("dayOfWeek", UNSET))

        def _parse_day_of_month(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        day_of_month = _parse_day_of_month(d.pop("dayOfMonth", UNSET))

        def _parse_week_of_month(data: object) -> None | Unset | WeekOfMonth | str:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | Unset | WeekOfMonth | str, data)

        week_of_month = _parse_week_of_month(d.pop("weekOfMonth", UNSET))

        def _parse_blocks(
            data: object,
        ) -> list[ReportScheduleBlockRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocks_type_0 = []
                _blocks_type_0 = data
                for blocks_type_0_item_data in _blocks_type_0:
                    blocks_type_0_item = ReportScheduleBlockRequest.from_dict(
                        blocks_type_0_item_data
                    )

                    blocks_type_0.append(blocks_type_0_item)

                return blocks_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ReportScheduleBlockRequest] | None | Unset, data)

        blocks = _parse_blocks(d.pop("blocks", UNSET))

        is_enabled = d.pop("isEnabled", UNSET)

        create_report_schedule_request = cls(
            workspace_id=workspace_id,
            name=name,
            frequency=frequency,
            channel_ids=channel_ids,
            cost_report_id=cost_report_id,
            dashboard_id=dashboard_id,
            delivery_hour=delivery_hour,
            time_zone=time_zone,
            day_of_week=day_of_week,
            day_of_month=day_of_month,
            week_of_month=week_of_month,
            blocks=blocks,
            is_enabled=is_enabled,
        )

        return create_report_schedule_request
