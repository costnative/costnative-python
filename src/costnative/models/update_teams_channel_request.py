from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamsChannelRequest")


@_attrs_define
class UpdateTeamsChannelRequest:
    """
    Attributes:
        webhook_url (str | Unset): The address of a Teams Workflows webhook, on a subdomain of
            `environment.api.powerplatform.com`. It is a credential, so no answer shows it. Left out, it stays as it is.
    """

    webhook_url: str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        webhook_url = self.webhook_url

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if webhook_url is not UNSET:
            field_dict["webhookUrl"] = webhook_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        webhook_url = d.pop("webhookUrl", UNSET)

        update_teams_channel_request = cls(
            webhook_url=webhook_url,
        )

        return update_teams_channel_request
