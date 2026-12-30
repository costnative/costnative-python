from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.event_type import EventType
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateWebhookChannelRequest")


@_attrs_define
class UpdateWebhookChannelRequest:
    """
    Attributes:
        url (str | Unset): The public `https` address the events are posted to. Its path can hold a credential, so an
            answer shows its host alone. Left out, it stays as it is.
        signing_secret (None | str | Unset): The secret that signs the deliveries, which is `whsec_` followed by the
            padded base64 of 24 to 64 random bytes. No answer shows it. Null removes it, and the deliveries are then not
            signed. Left out, it stays as it is.
        event_types (list[EventType | str] | Unset): The event types the webhook is sent without being named for them,
            in place of the ones it has. Every type but `cost_alert_not_evaluated`, which reaches the channels its cost
            alert names. `connection_stale` and `credit_runway` reach every webhook, chosen or not. An empty list removes
            them all. Left out, they stay as they are.
    """

    url: str | Unset = UNSET
    signing_secret: None | str | Unset = UNSET
    event_types: list[EventType | str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        url = self.url

        signing_secret: None | str | Unset
        if isinstance(self.signing_secret, Unset):
            signing_secret = UNSET
        else:
            signing_secret = self.signing_secret

        event_types: list[str] | Unset = UNSET
        if not isinstance(self.event_types, Unset):
            event_types = self.event_types

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if url is not UNSET:
            field_dict["url"] = url
        if signing_secret is not UNSET:
            field_dict["signingSecret"] = signing_secret
        if event_types is not UNSET:
            field_dict["eventTypes"] = event_types

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url = d.pop("url", UNSET)

        def _parse_signing_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signing_secret = _parse_signing_secret(d.pop("signingSecret", UNSET))

        event_types = cast(list[EventType | str], d.pop("eventTypes", UNSET))

        update_webhook_channel_request = cls(
            url=url,
            signing_secret=signing_secret,
            event_types=event_types,
        )

        return update_webhook_channel_request
