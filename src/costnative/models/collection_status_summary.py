from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.connection_status import ConnectionStatus
from ..models.delivery_cadence import DeliveryCadence
from ..models.delivery_period import DeliveryPeriod
from ..models.not_collecting_reason import NotCollectingReason
from ..models.provider_key import ProviderKey
from ..models.sync_failure_reason import SyncFailureReason
from ..models.sync_run_status import SyncRunStatus

if TYPE_CHECKING:
    from ..models.next_delivery import NextDelivery


T = TypeVar("T", bound="CollectionStatusSummary")


@_attrs_define
class CollectionStatusSummary:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        status (ConnectionStatus | str): Where the connection stands: `pending`, `connecting`, `active`, `syncing`,
            `error` or `disabled`. A disabled one is not collected.
        cadence (DeliveryCadence | str): How the cost arrives: `hourly`, `daily`, `monthToDate` for the running month
            read again each time, `monthlyInvoice` once the provider has billed the month, or `onUpload` when you send it.
        period (DeliveryPeriod | str): What one delivery covers: a `day` or a `month`.
        has_provider_total (bool): Whether Costnative also reads the provider's own total for each month, to compare its
            figures with.
        last_imported_at (datetime.datetime | None): When cost was last imported. Null before the first import.
        data_through_date (datetime.date | None): The latest day with imported cost. Null before the first import.
        next_delivery (NextDelivery | None): The delivery expected next. Null while the connection is not collecting,
            and for uploads until they follow a rhythm.
        days_overdue (int | None): How many days the next delivery is past its due day, negative before that day. Null
            when none is due.
        is_late (bool): Whether the next delivery is so far overdue that Costnative sends a notice about it.
        is_awaiting_first_import (bool): Whether the first import has not finished yet.
        last_sync_status (None | SyncRunStatus | str): How the last collection ended: `completed`, `partiallyCompleted`
            when it left rows out, or `failed`. Null before the first.
        last_sync_failure_reason (None | SyncFailureReason | str): What made the last collection fail: `throttled`,
            `quotaExceeded`, `restatementRefused`, `collectionStopped` or `processingFailed`. Null when it did not fail, and
            for any other failure.
        not_collecting_reason (None | NotCollectingReason | str): Why an enabled connection collects nothing on its own:
            `connectionLimit` when your organization has more connections than its plan allows, or
            `automaticSyncOffInWorkspaces` when every workspace it feeds turned automatic syncing off. Null while nothing
            holds it back.
    """

    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    status: ConnectionStatus | str
    cadence: DeliveryCadence | str
    period: DeliveryPeriod | str
    has_provider_total: bool
    last_imported_at: datetime.datetime | None
    data_through_date: datetime.date | None
    next_delivery: NextDelivery | None
    days_overdue: int | None
    is_late: bool
    is_awaiting_first_import: bool
    last_sync_status: None | SyncRunStatus | str
    last_sync_failure_reason: None | SyncFailureReason | str
    not_collecting_reason: None | NotCollectingReason | str

    def to_dict(self) -> dict[str, Any]:
        from ..models.next_delivery import NextDelivery

        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        status = self.status

        cadence = self.cadence

        period = self.period

        has_provider_total = self.has_provider_total

        last_imported_at: None | str
        if isinstance(self.last_imported_at, datetime.datetime):
            last_imported_at = sent_instant("last_imported_at", self.last_imported_at)

        else:
            last_imported_at = self.last_imported_at

        data_through_date: None | str
        if isinstance(self.data_through_date, datetime.date):
            data_through_date = sent_day("data_through_date", self.data_through_date)

        else:
            data_through_date = self.data_through_date

        next_delivery: dict[str, Any] | None
        if isinstance(self.next_delivery, (NextDelivery, Mapping)):
            next_delivery = sent_object("next_delivery", self.next_delivery)

        else:
            next_delivery = self.next_delivery

        days_overdue: int | None
        days_overdue = self.days_overdue

        is_late = self.is_late

        is_awaiting_first_import = self.is_awaiting_first_import

        last_sync_status: None | str
        last_sync_status = self.last_sync_status

        last_sync_failure_reason: None | str
        last_sync_failure_reason = self.last_sync_failure_reason

        not_collecting_reason: None | str
        not_collecting_reason = self.not_collecting_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "status": status,
                "cadence": cadence,
                "period": period,
                "hasProviderTotal": has_provider_total,
                "lastImportedAt": last_imported_at,
                "dataThroughDate": data_through_date,
                "nextDelivery": next_delivery,
                "daysOverdue": days_overdue,
                "isLate": is_late,
                "isAwaitingFirstImport": is_awaiting_first_import,
                "lastSyncStatus": last_sync_status,
                "lastSyncFailureReason": last_sync_failure_reason,
                "notCollectingReason": not_collecting_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.next_delivery import NextDelivery

        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        status = d.pop("status")

        cadence = d.pop("cadence")

        period = d.pop("period")

        has_provider_total = d.pop("hasProviderTotal")

        def _parse_last_imported_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_imported_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_imported_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_imported_at = _parse_last_imported_at(d.pop("lastImportedAt"))

        def _parse_data_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                data_through_date_type_0 = datetime.date.fromisoformat(data)

                return data_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        data_through_date = _parse_data_through_date(d.pop("dataThroughDate"))

        def _parse_next_delivery(data: object) -> NextDelivery | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                next_delivery_type_0 = NextDelivery.from_dict(data)

                return next_delivery_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(NextDelivery | None, data)

        next_delivery = _parse_next_delivery(d.pop("nextDelivery"))

        def _parse_days_overdue(data: object) -> int | None:
            if data is None:
                return data
            return cast(int | None, data)

        days_overdue = _parse_days_overdue(d.pop("daysOverdue"))

        is_late = d.pop("isLate")

        is_awaiting_first_import = d.pop("isAwaitingFirstImport")

        def _parse_last_sync_status(data: object) -> None | SyncRunStatus | str:
            if data is None:
                return data
            return cast(None | SyncRunStatus | str, data)

        last_sync_status = _parse_last_sync_status(d.pop("lastSyncStatus"))

        def _parse_last_sync_failure_reason(
            data: object,
        ) -> None | SyncFailureReason | str:
            if data is None:
                return data
            return cast(None | SyncFailureReason | str, data)

        last_sync_failure_reason = _parse_last_sync_failure_reason(
            d.pop("lastSyncFailureReason")
        )

        def _parse_not_collecting_reason(
            data: object,
        ) -> None | NotCollectingReason | str:
            if data is None:
                return data
            return cast(None | NotCollectingReason | str, data)

        not_collecting_reason = _parse_not_collecting_reason(
            d.pop("notCollectingReason")
        )

        collection_status_summary = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            status=status,
            cadence=cadence,
            period=period,
            has_provider_total=has_provider_total,
            last_imported_at=last_imported_at,
            data_through_date=data_through_date,
            next_delivery=next_delivery,
            days_overdue=days_overdue,
            is_late=is_late,
            is_awaiting_first_import=is_awaiting_first_import,
            last_sync_status=last_sync_status,
            last_sync_failure_reason=last_sync_failure_reason,
            not_collecting_reason=not_collecting_reason,
        )

        return collection_status_summary
