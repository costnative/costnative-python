from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.notification_channel_type import NotificationChannelType

if TYPE_CHECKING:
    from ..models.email_channel import EmailChannel
    from ..models.slack_channel import SlackChannel
    from ..models.teams_channel import TeamsChannel
    from ..models.webhook_channel import WebhookChannel


T = TypeVar("T", bound="NotificationChannel")


@_attrs_define
class NotificationChannel:
    """
    Attributes:
        id (str): The notification channel's ID.
        type_ (NotificationChannelType | str): The type of the channel, which names the one of `email`, `slack`, `teams`
            and `webhook` that holds its settings. The others are null.
        name (str): The notification channel's name.
        is_enabled (bool): Whether the channel delivers. `false` once Costnative's app was removed from the Slack
            workspace of a channel added with Add to Slack, which gets nothing until the app is added again.
        is_read_only (bool): Whether this API only reads the channel. `true` for a Slack channel added with Add to
            Slack, which is renamed and deleted in the console.
        email (EmailChannel | None): The settings of an email channel. Null for a channel of another type.
        slack (None | SlackChannel): The settings of a Slack channel. Null for a channel of another type.
        teams (None | TeamsChannel): The settings of a Teams channel. Null for a channel of another type.
        webhook (None | WebhookChannel): The settings of a webhook. Null for a channel of another type.
        created_at (datetime.datetime): When the notification channel was created.
        updated_at (datetime.datetime | None): When the notification channel last changed. Null before the first change.
    """

    id: str
    type_: NotificationChannelType | str
    name: str
    is_enabled: bool
    is_read_only: bool
    email: EmailChannel | None
    slack: None | SlackChannel
    teams: None | TeamsChannel
    webhook: None | WebhookChannel
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_channel import EmailChannel
        from ..models.slack_channel import SlackChannel
        from ..models.teams_channel import TeamsChannel
        from ..models.webhook_channel import WebhookChannel

        id = self.id

        type_ = self.type_

        name = self.name

        is_enabled = self.is_enabled

        is_read_only = self.is_read_only

        email: dict[str, Any] | None
        if isinstance(self.email, (EmailChannel, Mapping)):
            email = sent_object("email", self.email)

        else:
            email = self.email

        slack: dict[str, Any] | None
        if isinstance(self.slack, (SlackChannel, Mapping)):
            slack = sent_object("slack", self.slack)

        else:
            slack = self.slack

        teams: dict[str, Any] | None
        if isinstance(self.teams, (TeamsChannel, Mapping)):
            teams = sent_object("teams", self.teams)

        else:
            teams = self.teams

        webhook: dict[str, Any] | None
        if isinstance(self.webhook, (WebhookChannel, Mapping)):
            webhook = sent_object("webhook", self.webhook)

        else:
            webhook = self.webhook

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "type": type_,
                "name": name,
                "isEnabled": is_enabled,
                "isReadOnly": is_read_only,
                "email": email,
                "slack": slack,
                "teams": teams,
                "webhook": webhook,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.email_channel import EmailChannel
        from ..models.slack_channel import SlackChannel
        from ..models.teams_channel import TeamsChannel
        from ..models.webhook_channel import WebhookChannel

        d = dict(src_dict)
        id = d.pop("id")

        type_ = d.pop("type")

        name = d.pop("name")

        is_enabled = d.pop("isEnabled")

        is_read_only = d.pop("isReadOnly")

        def _parse_email(data: object) -> EmailChannel | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                email_type_0 = EmailChannel.from_dict(data)

                return email_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmailChannel | None, data)

        email = _parse_email(d.pop("email"))

        def _parse_slack(data: object) -> None | SlackChannel:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                slack_type_0 = SlackChannel.from_dict(data)

                return slack_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackChannel, data)

        slack = _parse_slack(d.pop("slack"))

        def _parse_teams(data: object) -> None | TeamsChannel:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                teams_type_0 = TeamsChannel.from_dict(data)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsChannel, data)

        teams = _parse_teams(d.pop("teams"))

        def _parse_webhook(data: object) -> None | WebhookChannel:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                webhook_type_0 = WebhookChannel.from_dict(data)

                return webhook_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | WebhookChannel, data)

        webhook = _parse_webhook(d.pop("webhook"))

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

        notification_channel = cls(
            id=id,
            type_=type_,
            name=name,
            is_enabled=is_enabled,
            is_read_only=is_read_only,
            email=email,
            slack=slack,
            teams=teams,
            webhook=webhook,
            created_at=created_at,
            updated_at=updated_at,
        )

        return notification_channel
