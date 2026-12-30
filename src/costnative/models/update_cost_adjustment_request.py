from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateCostAdjustmentRequest")


@_attrs_define
class UpdateCostAdjustmentRequest:
    """
    Attributes:
        name (str | Unset): The cost adjustment's name, by which a cost report names it. Spaces around it are dropped,
            and it cannot be blank. Left out, it stays as it is. At most 100 characters.
        percent (float | Unset): What is added to effective cost, in percent of it, such as `-10` for ten percent less.
            It has at most two decimals and is not 0. Left out, it stays as it is. From -90 to 100.
        start_date (datetime.date | Unset): The first day whose charges are adjusted. Left out, it stays as it is. From
            2000-01-01 to 2099-12-31.
        end_date (datetime.date | None | Unset): The last day whose charges are adjusted, itself included. Null removes
            it, so the cost adjustment has no end. Left out, it stays as it is. From the start date to 2099-12-31.
        provider (None | ProviderKey | str | Unset): The provider whose connections are all adjusted, those added later
            too, in place of the one in `connection_id`. Null is taken only beside a `connection_id`. Left out, it stays as
            it is.
        connection_id (None | str | Unset): The one connection that is adjusted, in place of every one of a `provider`.
            Null is taken only beside a `provider`. Left out, it stays as it is.
        service_names (list[str] | None | Unset): Replaces the only services that are adjusted, by the provider's name
            for them. Null adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank and
            each at most 512 characters.
        account_ids (list[str] | None | Unset): Replaces the only accounts that are adjusted, by the provider's own ID
            of them. Null adjusts every one. Left out, they stay as they are. From 1 to 50, each named once, none blank and
            each at most 512 characters.
        priority (int | Unset): The cost adjustment's place in the order. A lower one is tried first, and a charge takes
            the first one that covers it and no other. Of two that are equal, the one given it last goes first. Gaps are
            allowed, and the others keep theirs. Left out, it stays as it is. From 1 to 1000000.
    """

    name: str | Unset = UNSET
    percent: float | Unset = UNSET
    start_date: datetime.date | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET
    provider: None | ProviderKey | str | Unset = UNSET
    connection_id: None | str | Unset = UNSET
    service_names: list[str] | None | Unset = UNSET
    account_ids: list[str] | None | Unset = UNSET
    priority: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        percent = self.percent

        start_date: str | Unset = UNSET
        if not isinstance(self.start_date, Unset):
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

        priority = self.priority

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if percent is not UNSET:
            field_dict["percent"] = percent
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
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
        name = d.pop("name", UNSET)

        percent = d.pop("percent", UNSET)

        _start_date = d.pop("startDate", UNSET)
        start_date: datetime.date | Unset
        if isinstance(_start_date, Unset):
            start_date = UNSET
        else:
            start_date = datetime.date.fromisoformat(_start_date)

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

        priority = d.pop("priority", UNSET)

        update_cost_adjustment_request = cls(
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

        return update_cost_adjustment_request
