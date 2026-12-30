from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_change_part import CostChangePart

T = TypeVar("T", bound="AnomalyMainPart")


@_attrs_define
class AnomalyMainPart:
    """
    Attributes:
        part (CostChangePart | str): What the part is: `usage`, more use at the same price, `rate`, a higher price per
            unit, `rateWithUsage`, a higher average price while use grew too, `move`, the same work on other SKUs or models,
            or `new`, SKUs or models not used before.
        percent (float): The part's share of the rise in percent, rounded to the nearest 5. From 95 percent on it is
            `100`, the whole rise.
        offset (CostChangePart | str | None): The part that lowered the cost meanwhile, such as `usage` for less use.
            Null when none did by much.
    """

    part: CostChangePart | str
    percent: float
    offset: CostChangePart | str | None

    def to_dict(self) -> dict[str, Any]:
        part = self.part

        percent = self.percent

        offset: None | str
        offset = self.offset

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "part": part,
                "percent": percent,
                "offset": offset,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        part = d.pop("part")

        percent = d.pop("percent")

        def _parse_offset(data: object) -> CostChangePart | str | None:
            if data is None:
                return data
            return cast(CostChangePart | str | None, data)

        offset = _parse_offset(d.pop("offset"))

        anomaly_main_part = cls(
            part=part,
            percent=percent,
            offset=offset,
        )

        return anomaly_main_part
