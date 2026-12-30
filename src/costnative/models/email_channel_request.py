from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="EmailChannelRequest")


@_attrs_define
class EmailChannelRequest:
    """
    Attributes:
        recipients (list[str]): The addresses the channel sends to, one in each entry, from 1 to 25. Spaces around one
            are removed, and one repeated in any case is stored once.
    """

    recipients: list[str]

    def to_dict(self) -> dict[str, Any]:
        recipients = self.recipients

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "recipients": recipients,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        recipients = cast(list[str], d.pop("recipients"))

        email_channel_request = cls(
            recipients=recipients,
        )

        return email_channel_request
