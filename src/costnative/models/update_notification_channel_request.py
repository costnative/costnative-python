from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.update_email_channel_request import UpdateEmailChannelRequest
    from ..models.update_slack_channel_request import UpdateSlackChannelRequest
    from ..models.update_teams_channel_request import UpdateTeamsChannelRequest
    from ..models.update_webhook_channel_request import UpdateWebhookChannelRequest


T = TypeVar("T", bound="UpdateNotificationChannelRequest")


@_attrs_define
class UpdateNotificationChannelRequest:
    """
    Attributes:
        name (str | Unset): The notification channel's name. Left out, it stays as it is. At most 200 characters.
        email (None | Unset | UpdateEmailChannelRequest): The settings of an email channel to change. Refused for a
            channel of another type. Left out or null, they stay as they are.
        slack (None | Unset | UpdateSlackChannelRequest): The settings of a Slack channel to change. Refused for a
            channel of another type. Left out or null, they stay as they are.
        teams (None | Unset | UpdateTeamsChannelRequest): The settings of a Teams channel to change. Refused for a
            channel of another type. Left out or null, they stay as they are.
        webhook (None | Unset | UpdateWebhookChannelRequest): The settings of a webhook to change. Refused for a channel
            of another type. Left out or null, they stay as they are.
    """

    name: str | Unset = UNSET
    email: None | Unset | UpdateEmailChannelRequest = UNSET
    slack: None | Unset | UpdateSlackChannelRequest = UNSET
    teams: None | Unset | UpdateTeamsChannelRequest = UNSET
    webhook: None | Unset | UpdateWebhookChannelRequest = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.update_email_channel_request import UpdateEmailChannelRequest
        from ..models.update_slack_channel_request import UpdateSlackChannelRequest
        from ..models.update_teams_channel_request import UpdateTeamsChannelRequest
        from ..models.update_webhook_channel_request import UpdateWebhookChannelRequest

        name = self.name

        email: dict[str, Any] | None | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        elif isinstance(self.email, (UpdateEmailChannelRequest, Mapping)):
            email = sent_object("email", self.email)

        else:
            email = self.email

        slack: dict[str, Any] | None | Unset
        if isinstance(self.slack, Unset):
            slack = UNSET
        elif isinstance(self.slack, (UpdateSlackChannelRequest, Mapping)):
            slack = sent_object("slack", self.slack)

        else:
            slack = self.slack

        teams: dict[str, Any] | None | Unset
        if isinstance(self.teams, Unset):
            teams = UNSET
        elif isinstance(self.teams, (UpdateTeamsChannelRequest, Mapping)):
            teams = sent_object("teams", self.teams)

        else:
            teams = self.teams

        webhook: dict[str, Any] | None | Unset
        if isinstance(self.webhook, Unset):
            webhook = UNSET
        elif isinstance(self.webhook, (UpdateWebhookChannelRequest, Mapping)):
            webhook = sent_object("webhook", self.webhook)

        else:
            webhook = self.webhook

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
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
        from ..models.update_email_channel_request import UpdateEmailChannelRequest
        from ..models.update_slack_channel_request import UpdateSlackChannelRequest
        from ..models.update_teams_channel_request import UpdateTeamsChannelRequest
        from ..models.update_webhook_channel_request import UpdateWebhookChannelRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_email(data: object) -> None | Unset | UpdateEmailChannelRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                email_type_0 = UpdateEmailChannelRequest.from_dict(data)

                return email_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateEmailChannelRequest, data)

        email = _parse_email(d.pop("email", UNSET))

        def _parse_slack(data: object) -> None | Unset | UpdateSlackChannelRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                slack_type_0 = UpdateSlackChannelRequest.from_dict(data)

                return slack_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateSlackChannelRequest, data)

        slack = _parse_slack(d.pop("slack", UNSET))

        def _parse_teams(data: object) -> None | Unset | UpdateTeamsChannelRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                teams_type_0 = UpdateTeamsChannelRequest.from_dict(data)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateTeamsChannelRequest, data)

        teams = _parse_teams(d.pop("teams", UNSET))

        def _parse_webhook(data: object) -> None | Unset | UpdateWebhookChannelRequest:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                webhook_type_0 = UpdateWebhookChannelRequest.from_dict(data)

                return webhook_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateWebhookChannelRequest, data)

        webhook = _parse_webhook(d.pop("webhook", UNSET))

        update_notification_channel_request = cls(
            name=name,
            email=email,
            slack=slack,
            teams=teams,
            webhook=webhook,
        )

        return update_notification_channel_request
