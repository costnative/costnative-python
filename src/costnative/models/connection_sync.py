from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.connection_sync_status import ConnectionSyncStatus

T = TypeVar("T", bound="ConnectionSync")


@_attrs_define
class ConnectionSync:
    """
    Attributes:
        id (None | str): The sync's ID. Null until it ends.
        status (ConnectionSyncStatus | str): Where the sync stands: `pending` from when it was asked for until it ends,
            `completed`, `partiallyCompleted` when some rows could not be imported, or `failed`.
        started_at (datetime.datetime): When the sync started, or was asked for while it is `pending`.
        completed_at (datetime.datetime | None): When the sync ended. Null until then, and when no end was recorded.
        record_count (int): How many cost records the sync imported. `0` until it ends.
        rejected_row_count (int): How many rows of the provider's data could not be imported. With any, the sync's cost
            is incomplete. `0` until it ends.
        error_message (None | str): Why the sync failed, in the words of the collection. Null when it recorded no error.
    """

    id: None | str
    status: ConnectionSyncStatus | str
    started_at: datetime.datetime
    completed_at: datetime.datetime | None
    record_count: int
    rejected_row_count: int
    error_message: None | str

    def to_dict(self) -> dict[str, Any]:
        id: None | str
        id = self.id

        status = self.status

        started_at = sent_instant("started_at", self.started_at)

        completed_at: None | str
        if isinstance(self.completed_at, datetime.datetime):
            completed_at = sent_instant("completed_at", self.completed_at)

        else:
            completed_at = self.completed_at

        record_count = self.record_count

        rejected_row_count = self.rejected_row_count

        error_message: None | str
        error_message = self.error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "status": status,
                "startedAt": started_at,
                "completedAt": completed_at,
                "recordCount": record_count,
                "rejectedRowCount": rejected_row_count,
                "errorMessage": error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        id = _parse_id(d.pop("id"))

        status = d.pop("status")

        started_at = datetime.datetime.fromisoformat(d.pop("startedAt"))

        def _parse_completed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)

                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        completed_at = _parse_completed_at(d.pop("completedAt"))

        record_count = d.pop("recordCount")

        rejected_row_count = d.pop("rejectedRowCount")

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("errorMessage"))

        connection_sync = cls(
            id=id,
            status=status,
            started_at=started_at,
            completed_at=completed_at,
            record_count=record_count,
            rejected_row_count=rejected_row_count,
            error_message=error_message,
        )

        return connection_sync
