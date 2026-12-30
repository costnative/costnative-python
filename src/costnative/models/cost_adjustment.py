from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_day, sent_instant
from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="CostAdjustment")


@_attrs_define
class CostAdjustment:
    """
    Attributes:
        id (str): The cost adjustment's ID.
        name (str): The cost adjustment's name, by which a cost report names it.
        percent (float): What is added to effective cost, in percent of it, such as `-10` for ten percent less.
        start_date (datetime.date): The first day whose charges are adjusted.
        end_date (datetime.date | None): The last day whose charges are adjusted, itself included. Null when the cost
            adjustment has no end.
        provider (None | ProviderKey | str): The provider whose connections are all adjusted, those added later too,
            such as `aws`. Null when only one connection is.
        connection_id (None | str): The one connection that is adjusted. Null when every one of a provider is. Deleting
            the connection deletes the cost adjustment.
        service_names (list[str] | None): The only services that are adjusted, by the provider's name for them. Null
            when every one is.
        account_ids (list[str] | None): The only accounts that are adjusted, by the provider's own ID of them. Null when
            every one is.
        priority (int): The cost adjustment's place in the order, from 1. A lower one is tried first, and a charge takes
            the first one that covers it and no other. Gaps are allowed. Of two that are equal, the one given it last goes
            first.
        created_at (datetime.datetime): When the cost adjustment was created.
        updated_at (datetime.datetime | None): When the cost adjustment last changed. Null before the first change.
    """

    id: str
    name: str
    percent: float
    start_date: datetime.date
    end_date: datetime.date | None
    provider: None | ProviderKey | str
    connection_id: None | str
    service_names: list[str] | None
    account_ids: list[str] | None
    priority: int
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        percent = self.percent

        start_date = sent_day("start_date", self.start_date)

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        provider: None | str
        provider = self.provider

        connection_id: None | str
        connection_id = self.connection_id

        service_names: list[str] | None
        if isinstance(self.service_names, list):
            service_names = self.service_names

        else:
            service_names = self.service_names

        account_ids: list[str] | None
        if isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        priority = self.priority

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "percent": percent,
                "startDate": start_date,
                "endDate": end_date,
                "provider": provider,
                "connectionId": connection_id,
                "serviceNames": service_names,
                "accountIds": account_ids,
                "priority": priority,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        percent = d.pop("percent")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(d.pop("endDate"))

        def _parse_provider(data: object) -> None | ProviderKey | str:
            if data is None:
                return data
            return cast(None | ProviderKey | str, data)

        provider = _parse_provider(d.pop("provider"))

        def _parse_connection_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        connection_id = _parse_connection_id(d.pop("connectionId"))

        def _parse_service_names(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                service_names_type_0 = cast(list[str], data)

                return service_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        service_names = _parse_service_names(d.pop("serviceNames"))

        def _parse_account_ids(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        account_ids = _parse_account_ids(d.pop("accountIds"))

        priority = d.pop("priority")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        cost_adjustment = cls(
            id=id,
            name=name,
            percent=percent,
            start_date=start_date,
            end_date=end_date,
            provider=provider,
            connection_id=connection_id,
            service_names=service_names,
            account_ids=account_ids,
            priority=priority,
            created_at=created_at,
            updated_at=updated_at,
        )

        return cost_adjustment
