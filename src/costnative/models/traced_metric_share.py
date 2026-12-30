from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="TracedMetricShare")


@_attrs_define
class TracedMetricShare:
    """
    Attributes:
        segment_id (str): The direct segment that receives the share.
        percent (float): The segment's percent of the line, from 0 to 100.
    """

    segment_id: str
    percent: float

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        percent = self.percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "percent": percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        percent = d.pop("percent")

        traced_metric_share = cls(
            segment_id=segment_id,
            percent=percent,
        )

        return traced_metric_share
