from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant, sent_object
from ..models.business_metric_source_error_code import BusinessMetricSourceErrorCode
from ..models.business_metric_source_status import BusinessMetricSourceStatus
from ..models.business_metric_source_type import BusinessMetricSourceType
from ..models.provider_key import ProviderKey

if TYPE_CHECKING:
    from ..models.business_metric_source_query import BusinessMetricSourceQuery


T = TypeVar("T", bound="BusinessMetricSource")


@_attrs_define
class BusinessMetricSource:
    """
    Attributes:
        type_ (BusinessMetricSourceType | str): What fills the metric: `connection`, one of the organization's
            connections, or `aiUsage`, the AI usage the workspace's own tools report.
        connection_id (None | str): The connection the metric is filled from. Null when the workspace's own AI usage
            fills it.
        connection_name (None | str): The connection's name. Null when the workspace's own AI usage fills the metric.
        provider (None | ProviderKey | str): The connection's provider, such as `metronome`, which names the form
            `query` has. Null when the workspace's own AI usage fills the metric.
        query (BusinessMetricSourceQuery): What is read, under the name of its source. It is in normal form, with every
            field filled in, so it can differ from what was sent.
        status (BusinessMetricSourceStatus | str): How far the reading is: `pending` until every finished day is read,
            then `current`, or `failed` when the last read failed. The values read before a failure stay.
        read_from_date (datetime.date): The first day that is read.
        complete_through_date (datetime.date | None): The last day read in full. Null until the first read succeeds.
        last_succeeded_at (datetime.datetime | None): When a read last succeeded. Null before the first one does.
        last_attempt_at (datetime.datetime | None): When a read was last tried. Null before the first one.
        last_error_code (BusinessMetricSourceErrorCode | str | None): The code of the failure, such as `query_refused`,
            `connection_refused`, `scope_missing`, `throttled` or `unavailable`. New codes can be added. Null unless
            `status` is `failed`.
        last_error_message (None | str): What went wrong, in one sentence for a person to read. Null unless `status` is
            `failed`.
    """

    type_: BusinessMetricSourceType | str
    connection_id: None | str
    connection_name: None | str
    provider: None | ProviderKey | str
    query: BusinessMetricSourceQuery
    status: BusinessMetricSourceStatus | str
    read_from_date: datetime.date
    complete_through_date: datetime.date | None
    last_succeeded_at: datetime.datetime | None
    last_attempt_at: datetime.datetime | None
    last_error_code: BusinessMetricSourceErrorCode | str | None
    last_error_message: None | str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        connection_id: None | str
        connection_id = self.connection_id

        connection_name: None | str
        connection_name = self.connection_name

        provider: None | str
        provider = self.provider

        query = sent_object("query", self.query)

        status = self.status

        read_from_date = sent_day("read_from_date", self.read_from_date)

        complete_through_date: None | str
        if isinstance(self.complete_through_date, datetime.date):
            complete_through_date = sent_day(
                "complete_through_date", self.complete_through_date
            )

        else:
            complete_through_date = self.complete_through_date

        last_succeeded_at: None | str
        if isinstance(self.last_succeeded_at, datetime.datetime):
            last_succeeded_at = sent_instant(
                "last_succeeded_at", self.last_succeeded_at
            )

        else:
            last_succeeded_at = self.last_succeeded_at

        last_attempt_at: None | str
        if isinstance(self.last_attempt_at, datetime.datetime):
            last_attempt_at = sent_instant("last_attempt_at", self.last_attempt_at)

        else:
            last_attempt_at = self.last_attempt_at

        last_error_code: None | str
        last_error_code = self.last_error_code

        last_error_message: None | str
        last_error_message = self.last_error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "query": query,
                "status": status,
                "readFromDate": read_from_date,
                "completeThroughDate": complete_through_date,
                "lastSucceededAt": last_succeeded_at,
                "lastAttemptAt": last_attempt_at,
                "lastErrorCode": last_error_code,
                "lastErrorMessage": last_error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.business_metric_source_query import BusinessMetricSourceQuery

        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_connection_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connection_id = _parse_connection_id(d.pop("connectionId"))

        def _parse_connection_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connection_name = _parse_connection_name(d.pop("connectionName"))

        def _parse_provider(data: object) -> None | ProviderKey | str:
            if data is None:
                return data
            return cast(None | ProviderKey | str, data)

        provider = _parse_provider(d.pop("provider"))

        query = BusinessMetricSourceQuery.from_dict(d.pop("query"))

        status = d.pop("status")

        read_from_date = datetime.date.fromisoformat(d.pop("readFromDate"))

        def _parse_complete_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                complete_through_date_type_0 = datetime.date.fromisoformat(data)

                return complete_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        complete_through_date = _parse_complete_through_date(
            d.pop("completeThroughDate")
        )

        def _parse_last_succeeded_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_succeeded_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_succeeded_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_succeeded_at = _parse_last_succeeded_at(d.pop("lastSucceededAt"))

        def _parse_last_attempt_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_attempt_at_type_0 = datetime.datetime.fromisoformat(data)

                return last_attempt_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        last_attempt_at = _parse_last_attempt_at(d.pop("lastAttemptAt"))

        def _parse_last_error_code(
            data: object,
        ) -> BusinessMetricSourceErrorCode | str | None:
            if data is None:
                return data
            return cast(BusinessMetricSourceErrorCode | str | None, data)

        last_error_code = _parse_last_error_code(d.pop("lastErrorCode"))

        def _parse_last_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last_error_message = _parse_last_error_message(d.pop("lastErrorMessage"))

        business_metric_source = cls(
            type_=type_,
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            query=query,
            status=status,
            read_from_date=read_from_date,
            complete_through_date=complete_through_date,
            last_succeeded_at=last_succeeded_at,
            last_attempt_at=last_attempt_at,
            last_error_code=last_error_code,
            last_error_message=last_error_message,
        )

        return business_metric_source
