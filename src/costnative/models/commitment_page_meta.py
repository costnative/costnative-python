from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.unread_commitment_connection import UnreadCommitmentConnection


T = TypeVar("T", bound="CommitmentPageMeta")


@_attrs_define
class CommitmentPageMeta:
    """
    Attributes:
        unread_connections (list[UnreadCommitmentConnection]): The workspace's Azure connections whose last check was
            refused the commitments they hold, by name. The list has none of theirs, so an empty list does not mean that
            they hold none. Only Azure connections are named today: a connection of another provider that refuses the read
            is not. Empty when no check was refused.
    """

    unread_connections: list[UnreadCommitmentConnection]

    def to_dict(self) -> dict[str, Any]:
        unread_connections = []
        for unread_connections_item_data in self.unread_connections:
            unread_connections_item = sent_object(
                "unread_connections_item_data", unread_connections_item_data
            )

            unread_connections.append(unread_connections_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "unreadConnections": unread_connections,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.unread_commitment_connection import UnreadCommitmentConnection

        d = dict(src_dict)
        unread_connections = []
        _unread_connections = d.pop("unreadConnections")
        for unread_connections_item_data in _unread_connections:
            unread_connections_item = UnreadCommitmentConnection.from_dict(
                unread_connections_item_data
            )

            unread_connections.append(unread_connections_item)

        commitment_page_meta = cls(
            unread_connections=unread_connections,
        )

        return commitment_page_meta
