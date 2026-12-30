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


T = TypeVar("T", bound="UpdateReportScheduleRequest")


@_attrs_define
class UpdateReportScheduleRequest:
    """
    Attributes:
        name (str | Unset): The report schedule's name. Left out, it stays as it is. At most 200 characters.
        frequency (ReportScheduleFrequency | str | Unset): How often it is sent: `daily`, `weekdays` (Monday to Friday),
            `weekly`, `monthly`, or `onDemand` for only when someone asks. Left out, it stays as it is.
        delivery_hour (int | Unset): The hour of the day it is sent at, in `time_zone`. Left out, it stays as it is.
            From 0 to 23.
        time_zone (str | Unset): The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it stays as
            it is.
        channel_ids (list[str] | Unset): The email, Slack or Teams notification channels it is sent to. Left out, they
            stay as they are. 1 to 20.
        day_of_week (DayOfWeek | str | None | Unset): The weekday a `weekly` schedule is sent on, or a `monthly` one
            together with `week_of_month`. Null is taken only for a schedule that has no weekday. Left out, it stays as it
            is.
        day_of_month (int | None | Unset): The day of the month a `monthly` schedule is sent on, in place of a week of
            the month. Null is taken only for a schedule that has no day of the month. Left out, it stays as it is. From 1
            to 28.
        week_of_month (None | Unset | WeekOfMonth | str): The week of the month a `monthly` schedule is sent in, on
            `day_of_week`: `first`, `second`, `third`, `fourth` or `last`. It takes the place of a day of the month. Null is
            taken only for a schedule that has no week of the month. Left out, it stays as it is.
        blocks (list[ReportScheduleBlockRequest] | Unset): The message's sections, in order. An empty list returns to
            the standard message. Left out, they stay as they are. A dashboard takes none. At most 10, of which at most 3
            are `changes`.
        is_enabled (bool | Unset): Whether the report schedule is on. While it is off, no delivery is planned. Left out,
            it stays as it is.
    """

    name: str | Unset = UNSET
    frequency: ReportScheduleFrequency | str | Unset = UNSET
    delivery_hour: int | Unset = UNSET
    time_zone: str | Unset = UNSET
    channel_ids: list[str] | Unset = UNSET
    day_of_week: DayOfWeek | str | None | Unset = UNSET
    day_of_month: int | None | Unset = UNSET
    week_of_month: None | Unset | WeekOfMonth | str = UNSET
    blocks: list[ReportScheduleBlockRequest] | Unset = UNSET
    is_enabled: bool | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        frequency = self.frequency

        delivery_hour = self.delivery_hour

        time_zone = self.time_zone

        channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.channel_ids, Unset):
            channel_ids = self.channel_ids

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

        blocks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.blocks, Unset):
            blocks = []
            for blocks_item_data in self.blocks:
                blocks_item = sent_object("blocks_item_data", blocks_item_data)

                blocks.append(blocks_item)

        is_enabled = self.is_enabled

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if frequency is not UNSET:
            field_dict["frequency"] = frequency
        if delivery_hour is not UNSET:
            field_dict["deliveryHour"] = delivery_hour
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if channel_ids is not UNSET:
            field_dict["channelIds"] = channel_ids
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
        name = d.pop("name", UNSET)

        frequency = d.pop("frequency", UNSET)

        delivery_hour = d.pop("deliveryHour", UNSET)

        time_zone = d.pop("timeZone", UNSET)

        channel_ids = cast(list[str], d.pop("channelIds", UNSET))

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

        _blocks = d.pop("blocks", UNSET)
        blocks: list[ReportScheduleBlockRequest] | Unset = UNSET
        if _blocks is not UNSET:
            blocks = []
            for blocks_item_data in _blocks:
                blocks_item = ReportScheduleBlockRequest.from_dict(blocks_item_data)

                blocks.append(blocks_item)

        is_enabled = d.pop("isEnabled", UNSET)

        update_report_schedule_request = cls(
            name=name,
            frequency=frequency,
            delivery_hour=delivery_hour,
            time_zone=time_zone,
            channel_ids=channel_ids,
            day_of_week=day_of_week,
            day_of_month=day_of_month,
            week_of_month=week_of_month,
            blocks=blocks,
            is_enabled=is_enabled,
        )

        return update_report_schedule_request
