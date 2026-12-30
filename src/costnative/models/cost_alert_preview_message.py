from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.message_language import MessageLanguage
from ..models.notification_channel_type import NotificationChannelType

T = TypeVar("T", bound="CostAlertPreviewMessage")


@_attrs_define
class CostAlertPreviewMessage:
    """
    Attributes:
        date (datetime.date): The day the message is about.
        channel_type (NotificationChannelType | str): The kind of notification channel the message is written for.
        language (MessageLanguage | str): The language of the message. Always `en` here.
        subject (str): The message's subject.
        lines (list[str]): The message's text, line by line. For a `webhook`, each line is a field of its body as `name:
            value`.
        link_label (str): The label of the message's button.
        report_url (None | str): The address of the cost report the button opens. Null when it opens the Alerts page.
    """

    date: datetime.date
    channel_type: NotificationChannelType | str
    language: MessageLanguage | str
    subject: str
    lines: list[str]
    link_label: str
    report_url: None | str

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        channel_type = self.channel_type

        language = self.language

        subject = self.subject

        lines = self.lines

        link_label = self.link_label

        report_url: None | str
        report_url = self.report_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "channelType": channel_type,
                "language": language,
                "subject": subject,
                "lines": lines,
                "linkLabel": link_label,
                "reportUrl": report_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        channel_type = d.pop("channelType")

        language = d.pop("language")

        subject = d.pop("subject")

        lines = cast(list[str], d.pop("lines"))

        link_label = d.pop("linkLabel")

        def _parse_report_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        report_url = _parse_report_url(d.pop("reportUrl"))

        cost_alert_preview_message = cls(
            date=date,
            channel_type=channel_type,
            language=language,
            subject=subject,
            lines=lines,
            link_label=link_label,
            report_url=report_url,
        )

        return cost_alert_preview_message
