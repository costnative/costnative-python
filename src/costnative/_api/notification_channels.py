"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from collections.abc import Mapping
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_notification_channel_request import (
    CreateNotificationChannelRequest,
)
from ..models.email_channel_request import EmailChannelRequest
from ..models.notification_channel import NotificationChannel
from ..models.notification_channel_page import NotificationChannelPage
from ..models.slack_channel_request import SlackChannelRequest
from ..models.teams_channel_request import TeamsChannelRequest
from ..models.update_email_channel_request import UpdateEmailChannelRequest
from ..models.update_notification_channel_request import (
    UpdateNotificationChannelRequest,
)
from ..models.update_slack_channel_request import UpdateSlackChannelRequest
from ..models.update_teams_channel_request import UpdateTeamsChannelRequest
from ..models.update_webhook_channel_request import UpdateWebhookChannelRequest
from ..models.webhook_channel_request import WebhookChannelRequest
from ..types import UNSET, Unset

_CREATE: Operation[NotificationChannel] = Operation(
    "notification_channels.create",
    "POST",
    "/v1/notification-channels",
    {201: NotificationChannel.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "notification_channels.delete",
    "DELETE",
    "/v1/notification-channels/{notificationChannelId}",
    {},
)
_GET: Operation[NotificationChannel] = Operation(
    "notification_channels.get",
    "GET",
    "/v1/notification-channels/{notificationChannelId}",
    {200: NotificationChannel.from_dict},
    versioned=True,
)
_LIST: Operation[NotificationChannelPage] = Operation(
    "notification_channels.list",
    "GET",
    "/v1/notification-channels",
    {200: NotificationChannelPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[NotificationChannel] = Operation(
    "notification_channels.update",
    "PATCH",
    "/v1/notification-channels/{notificationChannelId}",
    {200: NotificationChannel.from_dict},
    versioned=True,
)


class NotificationChannelsResource(Resource):
    """The operations of ``client.notification_channels``."""

    def create(
        self,
        *,
        name: str,
        email: EmailChannelRequest | Mapping[str, Any] | None | Unset = UNSET,
        slack: None | SlackChannelRequest | Mapping[str, Any] | Unset = UNSET,
        teams: None | TeamsChannelRequest | Mapping[str, Any] | Unset = UNSET,
        webhook: None | Unset | WebhookChannelRequest | Mapping[str, Any] = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Create notification channel.

        Creates a notification channel that budgets, cost alerts, anomalies, expiring commitments, credit
        notices and stale connections deliver to as they are routed. Scheduled reports reach email, Slack and
        Teams channels only, never a webhook. A webhook also receives the state changes its `eventTypes`
        subscribe to. The body names exactly one of `email`, `slack`, `teams` and `webhook`, which is the type
        of the channel for good. A webhook created without a `signingSecret` is given one, which this answer
        returns once in `webhook.signingSecret`. A type of channel the organization's plan does not include is
        refused with 403 `plan_upgrade_required`. Needs an organization token with
        `createNotificationChannel`.

        It sends `POST /v1/notification-channels`.

        Args:
            name: The notification channel's name. At most 200 characters.
            email: Makes a channel that sends email. A request names exactly one of `email`, `slack`, `teams`
                and `webhook`, and the channel stays of that type.
            slack: Makes a channel that posts to Slack.
            teams: Makes a channel that posts to Microsoft Teams.
            webhook: Makes a webhook, which posts events to an address of your own.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateNotificationChannelRequest(
                name=name, email=email, slack=slack, teams=teams, webhook=webhook
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        notification_channel_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete notification channel.

        Deletes a notification channel and skips its pending deliveries. The channel is taken out of every
        cost alert, budget, workspace anomaly routing and report schedule that used it, and one left with no
        channel sends nothing until it is given another. Needs an organization token with
        `deleteNotificationChannel`.

        It sends `DELETE /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(notification_channel_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        notification_channel_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Get notification channel.

        Returns a notification channel. The address of a Slack, Teams or webhook channel is shown as its host
        alone, and a signing secret not at all. A channel added with Add to Slack has no address: it is shown
        with its Slack workspace and channel. Needs an organization token with `viewUsers`.

        It sends `GET /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(notification_channel_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[NotificationChannel, NotificationChannelPage]:
        """List notification channels.

        Returns the organization's notification channels, by name: email, Slack, Teams and webhooks. A Slack
        channel added with Add to Slack in the console is listed too and can only be read here. Needs an
        organization token with `viewUsers`.

        It sends `GET /v1/notification-channels`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    def update(
        self,
        notification_channel_id: str,
        *,
        name: str | Unset = UNSET,
        email: None | Unset | UpdateEmailChannelRequest | Mapping[str, Any] = UNSET,
        slack: None | Unset | UpdateSlackChannelRequest | Mapping[str, Any] = UNSET,
        teams: None | Unset | UpdateTeamsChannelRequest | Mapping[str, Any] = UNSET,
        webhook: None | Unset | UpdateWebhookChannelRequest | Mapping[str, Any] = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Update notification channel.

        Changes the fields the body names and returns the notification channel. A field left out keeps its
        value, and null is refused unless the field says otherwise. The settings are merged the same way:
        `email`, `slack`, `teams` or `webhook` changes only what it names. The type of a channel cannot
        change, so the settings of another type are refused with 400. Needs an organization token with
        `updateNotificationChannel`.

        It sends `PATCH /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            name: The notification channel's name. Left out, it stays as it is. At most 200 characters.
            email: The settings of an email channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            slack: The settings of a Slack channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            teams: The settings of a Teams channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            webhook: The settings of a webhook to change. Refused for a channel of another type. Left out or
                null, they stay as they are.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(notification_channel_id,),
            json=UpdateNotificationChannelRequest(
                name=name, email=email, slack=slack, teams=teams, webhook=webhook
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncNotificationChannelsResource(AsyncResource):
    """The operations of ``client.notification_channels``."""

    async def create(
        self,
        *,
        name: str,
        email: EmailChannelRequest | Mapping[str, Any] | None | Unset = UNSET,
        slack: None | SlackChannelRequest | Mapping[str, Any] | Unset = UNSET,
        teams: None | TeamsChannelRequest | Mapping[str, Any] | Unset = UNSET,
        webhook: None | Unset | WebhookChannelRequest | Mapping[str, Any] = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Create notification channel.

        Creates a notification channel that budgets, cost alerts, anomalies, expiring commitments, credit
        notices and stale connections deliver to as they are routed. Scheduled reports reach email, Slack and
        Teams channels only, never a webhook. A webhook also receives the state changes its `eventTypes`
        subscribe to. The body names exactly one of `email`, `slack`, `teams` and `webhook`, which is the type
        of the channel for good. A webhook created without a `signingSecret` is given one, which this answer
        returns once in `webhook.signingSecret`. A type of channel the organization's plan does not include is
        refused with 403 `plan_upgrade_required`. Needs an organization token with
        `createNotificationChannel`.

        It sends `POST /v1/notification-channels`.

        Args:
            name: The notification channel's name. At most 200 characters.
            email: Makes a channel that sends email. A request names exactly one of `email`, `slack`, `teams`
                and `webhook`, and the channel stays of that type.
            slack: Makes a channel that posts to Slack.
            teams: Makes a channel that posts to Microsoft Teams.
            webhook: Makes a webhook, which posts events to an address of your own.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateNotificationChannelRequest(
                name=name, email=email, slack=slack, teams=teams, webhook=webhook
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        notification_channel_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete notification channel.

        Deletes a notification channel and skips its pending deliveries. The channel is taken out of every
        cost alert, budget, workspace anomaly routing and report schedule that used it, and one left with no
        channel sends nothing until it is given another. Needs an organization token with
        `deleteNotificationChannel`.

        It sends `DELETE /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(notification_channel_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        notification_channel_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Get notification channel.

        Returns a notification channel. The address of a Slack, Teams or webhook channel is shown as its host
        alone, and a signing secret not at all. A channel added with Add to Slack has no address: it is shown
        with its Slack workspace and channel. Needs an organization token with `viewUsers`.

        It sends `GET /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(notification_channel_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[NotificationChannel, NotificationChannelPage]:
        """List notification channels.

        Returns the organization's notification channels, by name: email, Slack, Teams and webhooks. A Slack
        channel added with Add to Slack in the console is listed too and can only be read here. Needs an
        organization token with `viewUsers`.

        It sends `GET /v1/notification-channels`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    async def update(
        self,
        notification_channel_id: str,
        *,
        name: str | Unset = UNSET,
        email: None | Unset | UpdateEmailChannelRequest | Mapping[str, Any] = UNSET,
        slack: None | Unset | UpdateSlackChannelRequest | Mapping[str, Any] = UNSET,
        teams: None | Unset | UpdateTeamsChannelRequest | Mapping[str, Any] = UNSET,
        webhook: None | Unset | UpdateWebhookChannelRequest | Mapping[str, Any] = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> NotificationChannel:
        """Update notification channel.

        Changes the fields the body names and returns the notification channel. A field left out keeps its
        value, and null is refused unless the field says otherwise. The settings are merged the same way:
        `email`, `slack`, `teams` or `webhook` changes only what it names. The type of a channel cannot
        change, so the settings of another type are refused with 400. Needs an organization token with
        `updateNotificationChannel`.

        It sends `PATCH /v1/notification-channels/{notificationChannelId}`.

        Args:
            notification_channel_id: The notification channel's ID.
            name: The notification channel's name. Left out, it stays as it is. At most 200 characters.
            email: The settings of an email channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            slack: The settings of a Slack channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            teams: The settings of a Teams channel to change. Refused for a channel of another type. Left out
                or null, they stay as they are.
            webhook: The settings of a webhook to change. Refused for a channel of another type. Left out or
                null, they stay as they are.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(notification_channel_id,),
            json=UpdateNotificationChannelRequest(
                name=name, email=email, slack=slack, teams=teams, webhook=webhook
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
