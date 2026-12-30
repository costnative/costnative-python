from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.report_schedule_delivery import ReportScheduleDelivery


T = TypeVar("T", bound="ReportScheduleRun")


@_attrs_define
class ReportScheduleRun:
    """
    Attributes:
        id (str): The run's ID.
        scheduled_at (datetime.datetime): When the run was due, or when someone asked for the send.
        is_requested (bool): Whether someone asked for the send. `false` for one the schedule made.
        deliveries (list[ReportScheduleDelivery]): The delivery to each notification channel.
    """

    id: str
    scheduled_at: datetime.datetime
    is_requested: bool
    deliveries: list[ReportScheduleDelivery]

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        scheduled_at = sent_instant("scheduled_at", self.scheduled_at)

        is_requested = self.is_requested

        deliveries = []
        for deliveries_item_data in self.deliveries:
            deliveries_item = sent_object("deliveries_item_data", deliveries_item_data)

            deliveries.append(deliveries_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "scheduledAt": scheduled_at,
                "isRequested": is_requested,
                "deliveries": deliveries,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_schedule_delivery import ReportScheduleDelivery

        d = dict(src_dict)
        id = d.pop("id")

        scheduled_at = datetime.datetime.fromisoformat(d.pop("scheduledAt"))

        is_requested = d.pop("isRequested")

        deliveries = []
        _deliveries = d.pop("deliveries")
        for deliveries_item_data in _deliveries:
            deliveries_item = ReportScheduleDelivery.from_dict(deliveries_item_data)

            deliveries.append(deliveries_item)

        report_schedule_run = cls(
            id=id,
            scheduled_at=scheduled_at,
            is_requested=is_requested,
            deliveries=deliveries,
        )

        return report_schedule_run
