from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TeamsChannelRequest")


@_attrs_define
class TeamsChannelRequest:
    """
    Attributes:
        webhook_url (str): The address of a Teams Workflows webhook, on a subdomain of
            `environment.api.powerplatform.com`. It is a credential, so no answer shows it.
    """

    webhook_url: str

    def to_dict(self) -> dict[str, Any]:
        webhook_url = self.webhook_url

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "webhookUrl": webhook_url,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        webhook_url = d.pop("webhookUrl")

        teams_channel_request = cls(
            webhook_url=webhook_url,
        )

        return teams_channel_request
