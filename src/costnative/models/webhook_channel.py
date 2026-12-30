from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.event_type import EventType
from ..types import UNSET, Unset

T = TypeVar("T", bound="WebhookChannel")


@_attrs_define
class WebhookChannel:
    """
    Attributes:
        url_host (str): The host of the address the events are posted to, with its port when it names one. The rest of
            the address can hold a credential and is not shown.
        has_signing_secret (bool): Whether the deliveries are signed.
        event_types (list[EventType | str]): The event types the webhook is sent without being named for them.
            `connection_stale` and `credit_runway` reach every webhook, listed here or not.
        signing_secret (None | str | Unset): The secret that signs the deliveries, when none was sent and Costnative
            made one. Only the first answer to the create shows it, never a repeat with the same `Idempotency-Key`, so keep
            it.
    """

    url_host: str
    has_signing_secret: bool
    event_types: list[EventType | str]
    signing_secret: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        url_host = self.url_host

        has_signing_secret = self.has_signing_secret

        event_types = self.event_types

        signing_secret: None | str | Unset
        if isinstance(self.signing_secret, Unset):
            signing_secret = UNSET
        else:
            signing_secret = self.signing_secret

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "urlHost": url_host,
                "hasSigningSecret": has_signing_secret,
                "eventTypes": event_types,
            }
        )
        if signing_secret is not UNSET:
            field_dict["signingSecret"] = signing_secret

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url_host = d.pop("urlHost")

        has_signing_secret = d.pop("hasSigningSecret")

        event_types = cast(list[EventType | str], d.pop("eventTypes"))

        def _parse_signing_secret(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signing_secret = _parse_signing_secret(d.pop("signingSecret", UNSET))

        webhook_channel = cls(
            url_host=url_host,
            has_signing_secret=has_signing_secret,
            event_types=event_types,
            signing_secret=signing_secret,
        )

        return webhook_channel
