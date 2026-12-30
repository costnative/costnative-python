from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.email_channel_request import EmailChannelRequest
    from ..models.slack_channel_request import SlackChannelRequest
    from ..models.teams_channel_request import TeamsChannelRequest
    from ..models.webhook_channel_request import WebhookChannelRequest


T = TypeVar("T", bound="CreateNotificationChannelRequest")


@_attrs_define
class CreateNotificationChannelRequest:
    """
    Attributes:
        name (str): The notification channel's name. At most 200 characters.
        email (EmailChannelRequest | None | Unset): Makes a channel that sends email. A request names exactly one of
            `email`, `slack`, `teams` and `webhook`, and the channel stays of that type.
        slack (None | SlackChannelRequest | Unset): Makes a channel that posts to Slack.
        teams (None | TeamsChannelRequest | Unset): Makes a channel that posts to Microsoft Teams.
        webhook (None | Unset | WebhookChannelRequest): Makes a webhook, which posts events to an address of your own.
    """

    name: str
    email: EmailChannelRequest | None | Unset = UNSET
    slack: None | SlackChannelRequest | Unset = UNSET
    teams: None | TeamsChannelRequest | Unset = UNSET
    webhook: None | Unset | WebhookChannelRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.email_channel_request import EmailChannelRequest
        from ..models.slack_channel_request import SlackChannelRequest
        from ..models.teams_channel_request import TeamsChannelRequest
        from ..models.webhook_channel_request import WebhookChannelRequest

        name = self.name

        email: dict[str, Any] | None | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        elif isinstance(self.email, (EmailChannelRequest, Mapping)):
            email = sent_object("email", self.email)

        else:
            email = self.email

        slack: dict[str, Any] | None | Unset
        if isinstance(self.slack, Unset):
            slack = UNSET
        elif isinstance(self.slack, (SlackChannelRequest, Mapping)):
            slack = sent_object("slack", self.slack)

        else:
            slack = self.slack

        teams: dict[str, Any] | None | Unset
        if isinstance(self.teams, Unset):
            teams = UNSET
        elif isinstance(self.teams, (TeamsChannelRequest, Mapping)):
            teams = sent_object("teams", self.teams)

        else:
            teams = self.teams

        webhook: dict[str, Any] | None | Unset
        if isinstance(self.webhook, Unset):
            webhook = UNSET
        elif isinstance(self.webhook, (WebhookChannelRequest, Mapping)):
            webhook = sent_object("webhook", self.webhook)

        else:
            webhook = self.webhook

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if email is not UNSET:
            field_dict["email"] = email
        if slack is not UNSET:
            field_dict["slack"] = slack
        if teams is not UNSET:
            field_dict["teams"] = teams
        if webhook is not UNSET:
            field_dict["webhook"] = webhook

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.email_channel_request import EmailChannelRequest
        from ..models.slack_channel_request import SlackChannelRequest
        from ..models.teams_channel_request import TeamsChannelRequest
        from ..models.webhook_channel_request import WebhookChannelRequest

        d = dict(src_dict)
        name = d.pop("name")

        def _parse_email(data: object) -> EmailChannelRequest | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                email_type_0 = EmailChannelRequest.from_dict(data)

                return email_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(EmailChannelRequest | None | Unset, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_slack(data: object) -> None | SlackChannelRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                slack_type_0 = SlackChannelRequest.from_dict(data)

                return slack_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SlackChannelRequest | Unset, data)

        slack = _parse_slack(d.pop("slack", UNSET))

        def _parse_teams(data: object) -> None | TeamsChannelRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                teams_type_0 = TeamsChannelRequest.from_dict(data)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | TeamsChannelRequest | Unset, data)

        teams = _parse_teams(d.pop("teams", UNSET))

        def _parse_webhook(data: object) -> None | Unset | WebhookChannelRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                webhook_type_0 = WebhookChannelRequest.from_dict(data)

                return webhook_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | WebhookChannelRequest, data)

        webhook = _parse_webhook(d.pop("webhook", UNSET))

        create_notification_channel_request = cls(
            name=name,
            email=email,
            slack=slack,
            teams=teams,
            webhook=webhook,
        )

        return create_notification_channel_request
