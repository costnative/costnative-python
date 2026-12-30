from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostChangeSplit")


@_attrs_define
class CostChangeSplit:
    """
    Attributes:
        usage_change (None | str): The part that comes from using more or less, at the price per unit of the period
            before. AI tokens count together, at their average price. Null when nothing could be split.
        rate_change (None | str): The part that comes from paying more or less per unit, whether through a list price, a
            discount, a commitment or a free tier. Null when nothing could be split.
        mix_change (None | str): The part that comes from cost that started or stopped between the two periods, and for
            AI tokens from a move between models or token types. Null when nothing could be split.
        unsplit_change (str): The part that could not be split, such as cost whose bill states no SKU or quantity. The
            four parts add up to the change, up to rounding.
    """

    usage_change: None | str
    rate_change: None | str
    mix_change: None | str
    unsplit_change: str

    def to_dict(self) -> dict[str, Any]:
        usage_change: None | str
        usage_change = self.usage_change

        rate_change: None | str
        rate_change = self.rate_change

        mix_change: None | str
        mix_change = self.mix_change

        unsplit_change = self.unsplit_change

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "usageChange": usage_change,
                "rateChange": rate_change,
                "mixChange": mix_change,
                "unsplitChange": unsplit_change,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_usage_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        usage_change = _parse_usage_change(d.pop("usageChange"))

        def _parse_rate_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rate_change = _parse_rate_change(d.pop("rateChange"))

        def _parse_mix_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mix_change = _parse_mix_change(d.pop("mixChange"))

        unsplit_change = d.pop("unsplitChange")

        cost_change_split = cls(
            usage_change=usage_change,
            rate_change=rate_change,
            mix_change=mix_change,
            unsplit_change=unsplit_change,
        )

        return cost_change_split
