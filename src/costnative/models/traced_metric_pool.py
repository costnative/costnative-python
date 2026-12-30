from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.traced_metric_pool_reason import TracedMetricPoolReason

if TYPE_CHECKING:
    from ..models.traced_metric_share import TracedMetricShare


T = TypeVar("T", bound="TracedMetricPool")


@_attrs_define
class TracedMetricPool:
    """
    Attributes:
        group_values (list[str]): The line's values of the cost fields the split matches usage by, in their order. Empty
            when it matches by none, and when the token may not read a restricted tag key among them.
        weighed_date (datetime.date | None): The day whose usage gave the shares, up to 31 days before the line's own.
            Null when the whole line stays undistributed.
        shares (list[TracedMetricShare]): Each target's share of the line, in the order of the split. Empty when the
            whole line stays undistributed.
        unmapped_labels_percent (float | None): The percent of the line, from 0 to 100, that stays undistributed because
            no target takes the labels of its usage. Null when the whole line stays undistributed, for which
            `undistributed_reason` says why.
        unmeasured_percent (float): The percent of the line, from 0 to 100, that stays undistributed because the metric
            did not count its usage. `0` unless the split divides only the usage the metric counted.
        undistributed_reason (None | TracedMetricPoolReason | str): Why the whole line stays undistributed: it has no
            value for a cost field the split matches by (`emptyJoinValue`), its group has no usage (`noUsage`) or is beyond
            those the split weighs (`beyondCap`), or the metric did not count its usage (`unmeasured`). Null when the shares
            apply.
    """

    group_values: list[str]
    weighed_date: datetime.date | None
    shares: list[TracedMetricShare]
    unmapped_labels_percent: float | None
    unmeasured_percent: float
    undistributed_reason: None | TracedMetricPoolReason | str

    def to_dict(self) -> dict[str, Any]:
        group_values = self.group_values

        weighed_date: None | str
        if isinstance(self.weighed_date, datetime.date):
            weighed_date = sent_day("weighed_date", self.weighed_date)

        else:
            weighed_date = self.weighed_date

        shares = []
        for shares_item_data in self.shares:
            shares_item = sent_object("shares_item_data", shares_item_data)

            shares.append(shares_item)

        unmapped_labels_percent: float | None
        unmapped_labels_percent = self.unmapped_labels_percent

        unmeasured_percent = self.unmeasured_percent

        undistributed_reason: None | str
        undistributed_reason = self.undistributed_reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "groupValues": group_values,
                "weighedDate": weighed_date,
                "shares": shares,
                "unmappedLabelsPercent": unmapped_labels_percent,
                "unmeasuredPercent": unmeasured_percent,
                "undistributedReason": undistributed_reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.traced_metric_share import TracedMetricShare

        d = dict(src_dict)
        group_values = cast(list[str], d.pop("groupValues"))

        def _parse_weighed_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                weighed_date_type_0 = datetime.date.fromisoformat(data)

                return weighed_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        weighed_date = _parse_weighed_date(d.pop("weighedDate"))

        shares = []
        _shares = d.pop("shares")
        for shares_item_data in _shares:
            shares_item = TracedMetricShare.from_dict(shares_item_data)

            shares.append(shares_item)

        def _parse_unmapped_labels_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        unmapped_labels_percent = _parse_unmapped_labels_percent(
            d.pop("unmappedLabelsPercent")
        )

        unmeasured_percent = d.pop("unmeasuredPercent")

        def _parse_undistributed_reason(
            data: object,
        ) -> None | TracedMetricPoolReason | str:
            if data is None:
                return data
            return cast(None | TracedMetricPoolReason | str, data)

        undistributed_reason = _parse_undistributed_reason(d.pop("undistributedReason"))

        traced_metric_pool = cls(
            group_values=group_values,
            weighed_date=weighed_date,
            shares=shares,
            unmapped_labels_percent=unmapped_labels_percent,
            unmeasured_percent=unmeasured_percent,
            undistributed_reason=undistributed_reason,
        )

        return traced_metric_pool
