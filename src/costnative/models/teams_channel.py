from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TeamsChannel")


@_attrs_define
class TeamsChannel:
    """
    Attributes:
        url_host (str): The host of the address the channel posts to. The address itself is a credential and is not
            shown.
    """

    url_host: str

    def to_dict(self) -> dict[str, Any]:
        url_host = self.url_host

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "urlHost": url_host,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        url_host = d.pop("urlHost")

        teams_channel = cls(
            url_host=url_host,
        )

        return teams_channel
