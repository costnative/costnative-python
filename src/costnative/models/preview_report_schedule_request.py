from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.message_language import MessageLanguage
from ..models.notification_channel_type import NotificationChannelType
from ..models.report_schedule_frequency import ReportScheduleFrequency
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.report_schedule_block_request import ReportScheduleBlockRequest


T = TypeVar("T", bound="PreviewReportScheduleRequest")


@_attrs_define
class PreviewReportScheduleRequest:
    """
    Attributes:
        cost_report_id (str): The cost report the message is about. Required.
        frequency (ReportScheduleFrequency | str): How often it would be sent: `daily`, `weekdays` (Monday to Friday),
            `weekly`, `monthly`, or `onDemand` for only when someone asks.
        channel_type (None | NotificationChannelType | str | Unset): The kind of notification channel to write the
            message for: `email`, `slack` or `teams`. `webhook` has no preview. Left out, it is `email`.
        name (None | str | Unset): The report schedule's name, which the message states. Left out, it is the cost
            report's name. At most 200 characters.
        time_zone (None | str | Unset): The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it
            is the workspace's.
        language (MessageLanguage | str | None | Unset): The language of the message, `en` or `de`. Slack and Teams
            messages are always in English. Left out, it is `en`.
        blocks (list[ReportScheduleBlockRequest] | None | Unset): The message's sections, in order. Left out or empty,
            it is the standard message. At most 10, of which at most 3 are `changes`.
    """

    cost_report_id: str
    frequency: ReportScheduleFrequency | str
    channel_type: None | NotificationChannelType | str | Unset = UNSET
    name: None | str | Unset = UNSET
    time_zone: None | str | Unset = UNSET
    language: MessageLanguage | str | None | Unset = UNSET
    blocks: list[ReportScheduleBlockRequest] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        cost_report_id = self.cost_report_id

        frequency = self.frequency

        channel_type: None | str | Unset
        if isinstance(self.channel_type, Unset):
            channel_type = UNSET
        else:
            channel_type = self.channel_type

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        time_zone: None | str | Unset
        if isinstance(self.time_zone, Unset):
            time_zone = UNSET
        else:
            time_zone = self.time_zone

        language: None | str | Unset
        if isinstance(self.language, Unset):
            language = UNSET
        else:
            language = self.language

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

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "costReportId": cost_report_id,
                "frequency": frequency,
            }
        )
        if channel_type is not UNSET:
            field_dict["channelType"] = channel_type
        if name is not UNSET:
            field_dict["name"] = name
        if time_zone is not UNSET:
            field_dict["timeZone"] = time_zone
        if language is not UNSET:
            field_dict["language"] = language
        if blocks is not UNSET:
            field_dict["blocks"] = blocks

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_schedule_block_request import ReportScheduleBlockRequest

        d = dict(src_dict)
        cost_report_id = d.pop("costReportId")

        frequency = d.pop("frequency")

        def _parse_channel_type(
            data: object,
        ) -> None | NotificationChannelType | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | NotificationChannelType | str | Unset, data)

        channel_type = _parse_channel_type(d.pop("channelType", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_time_zone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        time_zone = _parse_time_zone(d.pop("timeZone", UNSET))

        def _parse_language(data: object) -> MessageLanguage | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(MessageLanguage | str | None | Unset, data)

        language = _parse_language(d.pop("language", UNSET))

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

        preview_report_schedule_request = cls(
            cost_report_id=cost_report_id,
            frequency=frequency,
            channel_type=channel_type,
            name=name,
            time_zone=time_zone,
            language=language,
            blocks=blocks,
        )

        return preview_report_schedule_request
