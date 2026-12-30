from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_measure import CostMeasure
from ..types import UNSET, Unset

T = TypeVar("T", bound="CalculationInputRequest")


@_attrs_define
class CalculationInputRequest:
    """
    Attributes:
        letter (str): The letter the formula names the input by, from `A` to `D`. Each can stand once.
        filter_ (None | str | Unset): Which of the cost report's cost the input counts, as CQL such as
            `tags->>'ai:token_type' = 'cache_read'` or as the cost filter document. Left out, it counts all of it.
        measure (CostMeasure | str | None | Unset): What the input adds up: `cost`, `usage`, `normalizedUsage` or
            `count`. Left out, it is `cost`.
    """

    letter: str
    filter_: None | str | Unset = UNSET
    measure: CostMeasure | str | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        measure: None | str | Unset
        if isinstance(self.measure, Unset):
            measure = UNSET
        else:
            measure = self.measure

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
            }
        )
        if filter_ is not UNSET:
            field_dict["filter"] = filter_
        if measure is not UNSET:
            field_dict["measure"] = measure

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        letter = d.pop("letter")

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        def _parse_measure(data: object) -> CostMeasure | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostMeasure | str | None | Unset, data)

        measure = _parse_measure(d.pop("measure", UNSET))

        calculation_input_request = cls(
            letter=letter,
            filter_=filter_,
            measure=measure,
        )

        return calculation_input_request
