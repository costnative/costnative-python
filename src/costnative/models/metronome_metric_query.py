from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.metronome_metric_group_by import MetronomeMetricGroupBy
from ..models.metronome_metric_query_type import MetronomeMetricQueryType

T = TypeVar("T", bound="MetronomeMetricQuery")


@_attrs_define
class MetronomeMetricQuery:
    """
    Attributes:
        type_ (MetronomeMetricQueryType | str): `revenue`, the amounts invoiced, or `usage`, one billable metric.
        currency (None | str): The currency of the revenue. Null with the type `usage`.
        billable_metric_id (None | str): The ID of the billable metric. Null with the type `revenue`.
        group_by (list[MetronomeMetricGroupBy | str]): What the value is split by, which can only be `customer`. Empty
            when there is one value a day. At most 1.
    """

    type_: MetronomeMetricQueryType | str
    currency: None | str
    billable_metric_id: None | str
    group_by: list[MetronomeMetricGroupBy | str]

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        currency: None | str
        currency = self.currency

        billable_metric_id: None | str
        billable_metric_id = self.billable_metric_id

        group_by = self.group_by

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "currency": currency,
                "billableMetricId": billable_metric_id,
                "groupBy": group_by,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        def _parse_billable_metric_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        billable_metric_id = _parse_billable_metric_id(d.pop("billableMetricId"))

        group_by = cast(list[MetronomeMetricGroupBy | str], d.pop("groupBy"))

        metronome_metric_query = cls(
            type_=type_,
            currency=currency,
            billable_metric_id=billable_metric_id,
            group_by=group_by,
        )

        return metronome_metric_query
