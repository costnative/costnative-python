from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.metronome_metric_group_by import MetronomeMetricGroupBy
from ..models.metronome_metric_query_type import MetronomeMetricQueryType
from ..types import UNSET, Unset

T = TypeVar("T", bound="MetronomeMetricQueryRequest")


@_attrs_define
class MetronomeMetricQueryRequest:
    """
    Attributes:
        type_ (MetronomeMetricQueryType | str): `revenue`, the amounts invoiced, or `usage`, one billable metric.
        currency (None | str | Unset): The currency of the revenue, as an ISO 4217 code such as `USD`, only with the
            type `revenue`.
        billable_metric_id (None | str | Unset): The ID of the billable metric, a UUID. Required with the type `usage`,
            refused with `revenue`.
        group_by (list[MetronomeMetricGroupBy | str] | None | Unset): What the value is split by, which can only be
            `customer`. Left out, there is one value a day. At most 1.
    """

    type_: MetronomeMetricQueryType | str
    currency: None | str | Unset = UNSET
    billable_metric_id: None | str | Unset = UNSET
    group_by: list[MetronomeMetricGroupBy | str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        currency: None | str | Unset
        if isinstance(self.currency, Unset):
            currency = UNSET
        else:
            currency = self.currency

        billable_metric_id: None | str | Unset
        if isinstance(self.billable_metric_id, Unset):
            billable_metric_id = UNSET
        else:
            billable_metric_id = self.billable_metric_id

        group_by: list[str] | None | Unset
        if isinstance(self.group_by, Unset):
            group_by = UNSET
        elif isinstance(self.group_by, list):
            group_by = self.group_by

        else:
            group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
            }
        )
        if currency is not UNSET:
            field_dict["currency"] = currency
        if billable_metric_id is not UNSET:
            field_dict["billableMetricId"] = billable_metric_id
        if group_by is not UNSET:
            field_dict["groupBy"] = group_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_currency(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        currency = _parse_currency(d.pop("currency", UNSET))

        def _parse_billable_metric_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        billable_metric_id = _parse_billable_metric_id(d.pop("billableMetricId", UNSET))

        def _parse_group_by(
            data: object,
        ) -> list[MetronomeMetricGroupBy | str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                group_by_type_0 = cast(list[MetronomeMetricGroupBy | str], data)

                return group_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MetronomeMetricGroupBy | str] | None | Unset, data)

        group_by = _parse_group_by(d.pop("groupBy", UNSET))

        metronome_metric_query_request = cls(
            type_=type_,
            currency=currency,
            billable_metric_id=billable_metric_id,
            group_by=group_by,
        )

        return metronome_metric_query_request
