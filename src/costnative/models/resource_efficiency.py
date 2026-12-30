from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ResourceEfficiency")


@_attrs_define
class ResourceEfficiency:
    """
    Attributes:
        requested (float): What containers requested, in core-hours for CPU and GiB-hours for memory.
        used (float): What containers used, in core-hours for CPU and GiB-hours for memory.
        peak (float): What containers would have used at each one's highest usage of the day all day long, in core-hours
            for CPU and GiB-hours for memory.
        used_percent (float | None): The usage in percent of the request, above 100 when containers used more. Null when
            nothing was requested.
        peak_percent (float | None): The peak in percent of the request. Above 100, containers need more at times than
            they request. Null when nothing was requested.
    """

    requested: float
    used: float
    peak: float
    used_percent: float | None
    peak_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        requested = self.requested

        used = self.used

        peak = self.peak

        used_percent: float | None
        used_percent = self.used_percent

        peak_percent: float | None
        peak_percent = self.peak_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "requested": requested,
                "used": used,
                "peak": peak,
                "usedPercent": used_percent,
                "peakPercent": peak_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        requested = d.pop("requested")

        used = d.pop("used")

        peak = d.pop("peak")

        def _parse_used_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        used_percent = _parse_used_percent(d.pop("usedPercent"))

        def _parse_peak_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        peak_percent = _parse_peak_percent(d.pop("peakPercent"))

        resource_efficiency = cls(
            requested=requested,
            used=used,
            peak=peak,
            used_percent=used_percent,
            peak_percent=peak_percent,
        )

        return resource_efficiency
