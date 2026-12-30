from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateCostAdjustmentRequest")


@_attrs_define
class CreateCostAdjustmentRequest:
    """
    Attributes:
        name (str): The cost adjustment's name, by which a cost report names it. Spaces around it are dropped, and it
            cannot be blank. At most 100 characters.
        percent (float): What is added to effective cost, in percent of it, such as `-10` for ten percent less. It has
            at most two decimals and is not 0. From -90 to 100.
        start_date (datetime.date): The first day whose charges are adjusted. From 2000-01-01 to 2099-12-31.
        end_date (datetime.date | None | Unset): The last day whose charges are adjusted, itself included. Left out, the
            cost adjustment has no end. From `start_date` to 2099-12-31.
        provider (None | ProviderKey | str | Unset): The provider whose connections are all adjusted, those added later
            too, such as `aws`. Send this or `connection_id`, never both.
        connection_id (None | str | Unset): The one connection that is adjusted. Send this or `provider`, never both.
        service_names (list[str] | None | Unset): The only services that are adjusted, by the provider's name for them.
            Left out or null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
        account_ids (list[str] | None | Unset): The only accounts that are adjusted, by the provider's own ID of them.
            Left out or null, every one is. From 1 to 50, each named once, none blank and each at most 512 characters.
        priority (int | None | Unset): The cost adjustment's place in the order. A lower one is tried first, and a
            charge takes the first one that covers it and no other. Of two that are equal, the one given it last goes first.
            Gaps are allowed, and the others keep theirs. Left out, it comes after all the others. Send one when another has
            1000000 already. From 1 to 1000000.
    """

    name: str
    percent: float
    start_date: datetime.date
    end_date: datetime.date | None | Unset = UNSET
    provider: None | ProviderKey | str | Unset = UNSET
    connection_id: None | str | Unset = UNSET
    service_names: list[str] | None | Unset = UNSET
    account_ids: list[str] | None | Unset = UNSET
    priority: int | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        percent = self.percent

        start_date = sent_day("start_date", self.start_date)

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        provider: None | str | Unset
        if isinstance(self.provider, Unset):
            provider = UNSET
        else:
            provider = self.provider

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        service_names: list[str] | None | Unset
        if isinstance(self.service_names, Unset):
            service_names = UNSET
        elif isinstance(self.service_names, list):
            service_names = self.service_names

        else:
            service_names = self.service_names

        account_ids: list[str] | None | Unset
        if isinstance(self.account_ids, Unset):
            account_ids = UNSET
        elif isinstance(self.account_ids, list):
            account_ids = self.account_ids

        else:
            account_ids = self.account_ids

        priority: int | None | Unset
        if isinstance(self.priority, Unset):
            priority = UNSET
        else:
            priority = self.priority

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "percent": percent,
                "startDate": start_date,
            }
        )
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if provider is not UNSET:
            field_dict["provider"] = provider
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if service_names is not UNSET:
            field_dict["serviceNames"] = service_names
        if account_ids is not UNSET:
            field_dict["accountIds"] = account_ids
        if priority is not UNSET:
            field_dict["priority"] = priority

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        percent = d.pop("percent")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        def _parse_provider(data: object) -> None | ProviderKey | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | ProviderKey | str | Unset, data)

        provider = _parse_provider(d.pop("provider", UNSET))

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connectionId", UNSET))

        def _parse_service_names(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                service_names_type_0 = cast(list[str], data)

                return service_names_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        service_names = _parse_service_names(d.pop("serviceNames", UNSET))

        def _parse_account_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                account_ids_type_0 = cast(list[str], data)

                return account_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        account_ids = _parse_account_ids(d.pop("accountIds", UNSET))

        def _parse_priority(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        priority = _parse_priority(d.pop("priority", UNSET))

        create_cost_adjustment_request = cls(
            name=name,
            percent=percent,
            start_date=start_date,
            end_date=end_date,
            provider=provider,
            connection_id=connection_id,
            service_names=service_names,
            account_ids=account_ids,
            priority=priority,
        )

        return create_cost_adjustment_request
