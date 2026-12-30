from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="UnreadCommitmentConnection")


@_attrs_define
class UnreadCommitmentConnection:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `azure`.
        detail (None | str): What the provider refused and what to grant, in words for a person to read. Null when the
            check recorded none.
    """

    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    detail: None | str

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        detail: None | str
        detail = self.detail

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "detail": detail,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        def _parse_detail(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        detail = _parse_detail(d.pop("detail"))

        unread_commitment_connection = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            detail=detail,
        )

        return unread_commitment_connection
