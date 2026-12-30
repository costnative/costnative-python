from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateEmailChannelRequest")


@_attrs_define
class UpdateEmailChannelRequest:
    """
    Attributes:
        recipients (list[str] | Unset): The addresses the channel sends to, one in each entry, from 1 to 25, in place of
            the ones it has. Spaces around one are removed, and one repeated in any case is stored once. Left out, they stay
            as they are.
    """

    recipients: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        recipients: list[str] | Unset = UNSET
        if not isinstance(self.recipients, Unset):
            recipients = self.recipients

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if recipients is not UNSET:
            field_dict["recipients"] = recipients

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        recipients = cast(list[str], d.pop("recipients", UNSET))

        update_email_channel_request = cls(
            recipients=recipients,
        )

        return update_email_channel_request
