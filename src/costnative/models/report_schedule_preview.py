from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.message_language import MessageLanguage
from ..models.notification_channel_type import NotificationChannelType

if TYPE_CHECKING:
    from ..models.report_schedule_preview_block import ReportSchedulePreviewBlock
    from ..models.report_schedule_preview_figures import ReportSchedulePreviewFigures


T = TypeVar("T", bound="ReportSchedulePreview")


@_attrs_define
class ReportSchedulePreview:
    """
    Attributes:
        channel_type (NotificationChannelType | str): The kind of notification channel the message is written for:
            `email`, `slack` or `teams`.
        language (MessageLanguage | str): The language of the message, `en` or `de`.
        subject (str): The subject of the email, which names the report schedule and its cost report or dashboard.
        figures (None | ReportSchedulePreviewFigures): The figures a `summary` section states. Null when `is_link_only`
            is `true`.
        blocks (list[ReportSchedulePreviewBlock]): The message's sections, in order, as the channel shows them. A Slack
            message is shortened to what Slack takes.
        is_link_only (bool): Whether the message would hold only a link, because the cost report could not be read.
            `blocks` is then empty.
    """

    channel_type: NotificationChannelType | str
    language: MessageLanguage | str
    subject: str
    figures: None | ReportSchedulePreviewFigures
    blocks: list[ReportSchedulePreviewBlock]
    is_link_only: bool

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_schedule_preview_figures import (
            ReportSchedulePreviewFigures,
        )

        channel_type = self.channel_type

        language = self.language

        subject = self.subject

        figures: dict[str, Any] | None
        if isinstance(self.figures, (ReportSchedulePreviewFigures, Mapping)):
            figures = sent_object("figures", self.figures)

        else:
            figures = self.figures

        blocks = []
        for blocks_item_data in self.blocks:
            blocks_item = sent_object("blocks_item_data", blocks_item_data)

            blocks.append(blocks_item)

        is_link_only = self.is_link_only

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channelType": channel_type,
                "language": language,
                "subject": subject,
                "figures": figures,
                "blocks": blocks,
                "isLinkOnly": is_link_only,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_schedule_preview_block import ReportSchedulePreviewBlock
        from ..models.report_schedule_preview_figures import (
            ReportSchedulePreviewFigures,
        )

        d = dict(src_dict)
        channel_type = d.pop("channelType")

        language = d.pop("language")

        subject = d.pop("subject")

        def _parse_figures(data: object) -> None | ReportSchedulePreviewFigures:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                figures_type_0 = ReportSchedulePreviewFigures.from_dict(data)

                return figures_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportSchedulePreviewFigures, data)

        figures = _parse_figures(d.pop("figures"))

        blocks = []
        _blocks = d.pop("blocks")
        for blocks_item_data in _blocks:
            blocks_item = ReportSchedulePreviewBlock.from_dict(blocks_item_data)

            blocks.append(blocks_item)

        is_link_only = d.pop("isLinkOnly")

        report_schedule_preview = cls(
            channel_type=channel_type,
            language=language,
            subject=subject,
            figures=figures,
            blocks=blocks,
            is_link_only=is_link_only,
        )

        return report_schedule_preview
