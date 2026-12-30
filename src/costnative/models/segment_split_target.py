from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="SegmentSplitTarget")


@_attrs_define
class SegmentSplitTarget:
    """
    Attributes:
        segment_id (str): The direct segment that receives the share.
        percent (float | None): The target's percent of the pool in a percent split. Null for any other split.
        match_values (list[str]): The labels a business metric split gives this target besides the segment's own name,
            compared without case. Empty when there are none.
        match_pattern (None | str): A regular expression in RE2 syntax for the labels a business metric split gives this
            target. Null when it has none.
    """

    segment_id: str
    percent: float | None
    match_values: list[str]
    match_pattern: None | str

    def to_dict(self) -> dict[str, Any]:
        segment_id = self.segment_id

        percent: float | None
        percent = self.percent

        match_values = self.match_values

        match_pattern: None | str
        match_pattern = self.match_pattern

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "segmentId": segment_id,
                "percent": percent,
                "matchValues": match_values,
                "matchPattern": match_pattern,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        segment_id = d.pop("segmentId")

        def _parse_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        percent = _parse_percent(d.pop("percent"))

        match_values = cast(list[str], d.pop("matchValues"))

        def _parse_match_pattern(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        match_pattern = _parse_match_pattern(d.pop("matchPattern"))

        segment_split_target = cls(
            segment_id=segment_id,
            percent=percent,
            match_values=match_values,
            match_pattern=match_pattern,
        )

        return segment_split_target
