from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SlackChannel")


@_attrs_define
class SlackChannel:
    """
    Attributes:
        url_host (None | str): The host of the address the channel posts to. The address itself is a credential and is
            not shown. Null for a channel added with Add to Slack, which has no address.
        slack_workspace_name (None | str): The Slack workspace the channel is in. Null for a channel with an address,
            and when Slack did not name it.
        slack_channel_name (None | str): The channel in Slack, or the person a direct message goes to. Null for a
            channel with an address, and when Slack did not name it.
    """

    url_host: None | str
    slack_workspace_name: None | str
    slack_channel_name: None | str

    def to_dict(self) -> dict[str, Any]:
        url_host: None | str
        url_host = self.url_host

        slack_workspace_name: None | str
        slack_workspace_name = self.slack_workspace_name

        slack_channel_name: None | str
        slack_channel_name = self.slack_channel_name

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "urlHost": url_host,
                "slackWorkspaceName": slack_workspace_name,
                "slackChannelName": slack_channel_name,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_url_host(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url_host = _parse_url_host(d.pop("urlHost"))

        def _parse_slack_workspace_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slack_workspace_name = _parse_slack_workspace_name(d.pop("slackWorkspaceName"))

        def _parse_slack_channel_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        slack_channel_name = _parse_slack_channel_name(d.pop("slackChannelName"))

        slack_channel = cls(
            url_host=url_host,
            slack_workspace_name=slack_workspace_name,
            slack_channel_name=slack_channel_name,
        )

        return slack_channel
