from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.provider_key import ProviderKey

T = TypeVar("T", bound="BilledThroughConnection")


@_attrs_define
class BilledThroughConnection:
    """
    Attributes:
        connection_id (str): The connection's ID.
        connection_name (str): The connection's name.
        provider (ProviderKey | str): The provider's key, such as `aws`.
        billed_through_date (datetime.date | None): The last day the connection is billed through. Null before its first
            bill.
    """

    connection_id: str
    connection_name: str
    provider: ProviderKey | str
    billed_through_date: datetime.date | None

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        connection_name = self.connection_name

        provider = self.provider

        billed_through_date: None | str
        if isinstance(self.billed_through_date, datetime.date):
            billed_through_date = sent_day(
                "billed_through_date", self.billed_through_date
            )

        else:
            billed_through_date = self.billed_through_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "connectionId": connection_id,
                "connectionName": connection_name,
                "provider": provider,
                "billedThroughDate": billed_through_date,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        connection_id = d.pop("connectionId")

        connection_name = d.pop("connectionName")

        provider = d.pop("provider")

        def _parse_billed_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                billed_through_date_type_0 = datetime.date.fromisoformat(data)

                return billed_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        billed_through_date = _parse_billed_through_date(d.pop("billedThroughDate"))

        billed_through_connection = cls(
            connection_id=connection_id,
            connection_name=connection_name,
            provider=provider,
            billed_through_date=billed_through_date,
        )

        return billed_through_connection
