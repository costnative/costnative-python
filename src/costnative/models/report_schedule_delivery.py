from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant
from ..models.notification_delivery_status import NotificationDeliveryStatus

T = TypeVar("T", bound="ReportScheduleDelivery")


@_attrs_define
class ReportScheduleDelivery:
    """
    Attributes:
        channel_id (None | str): The notification channel it was sent to. Null when the channel has been deleted since.
        channel_name (None | str): The notification channel's name. Null when the channel has been deleted since.
        status (NotificationDeliveryStatus | str): How the delivery stands: `pending`, `running`, `completed`, `failed`
            or `skipped`.
        attempt_count (int): How many times the delivery has been tried.
        max_attempts (int): How many times the delivery is tried before it counts as failed.
        created_at (datetime.datetime): When the delivery was created.
        delivered_at (datetime.datetime | None): When the message was delivered. Null until it has been.
        next_attempt_at (datetime.datetime | None): When the delivery is tried next. Null when no further try is
            planned.
    """

    channel_id: None | str
    channel_name: None | str
    status: NotificationDeliveryStatus | str
    attempt_count: int
    max_attempts: int
    created_at: datetime.datetime
    delivered_at: datetime.datetime | None
    next_attempt_at: datetime.datetime | None

    def to_dict(self) -> dict[str, Any]:
        channel_id: None | str
        channel_id = self.channel_id

        channel_name: None | str
        channel_name = self.channel_name

        status = self.status

        attempt_count = self.attempt_count

        max_attempts = self.max_attempts

        created_at = sent_instant("created_at", self.created_at)

        delivered_at: None | str
        if isinstance(self.delivered_at, datetime.datetime):
            delivered_at = sent_instant("delivered_at", self.delivered_at)

        else:
            delivered_at = self.delivered_at

        next_attempt_at: None | str
        if isinstance(self.next_attempt_at, datetime.datetime):
            next_attempt_at = sent_instant("next_attempt_at", self.next_attempt_at)

        else:
            next_attempt_at = self.next_attempt_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "channelId": channel_id,
                "channelName": channel_name,
                "status": status,
                "attemptCount": attempt_count,
                "maxAttempts": max_attempts,
                "createdAt": created_at,
                "deliveredAt": delivered_at,
                "nextAttemptAt": next_attempt_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_channel_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_id = _parse_channel_id(d.pop("channelId"))

        def _parse_channel_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        channel_name = _parse_channel_name(d.pop("channelName"))

        status = d.pop("status")

        attempt_count = d.pop("attemptCount")

        max_attempts = d.pop("maxAttempts")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_delivered_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)

                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt"))

        def _parse_next_attempt_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return next_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        next_attempt_at = _parse_next_attempt_at(d.pop("nextAttemptAt"))

        report_schedule_delivery = cls(
            channel_id=channel_id,
            channel_name=channel_name,
            status=status,
            attempt_count=attempt_count,
            max_attempts=max_attempts,
            created_at=created_at,
            delivered_at=delivered_at,
            next_attempt_at=next_attempt_at,
        )

        return report_schedule_delivery
