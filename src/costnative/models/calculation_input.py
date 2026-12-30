from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_measure import CostMeasure

T = TypeVar("T", bound="CalculationInput")


@_attrs_define
class CalculationInput:
    """
    Attributes:
        letter (str): The letter the formula names the input by, from `A` to `D`.
        filter_ (None | str): Which of the cost report's cost the input counts, as the cost filter document. Null when
            it counts all of it.
        measure (CostMeasure | str): What the input adds up: `cost`, `usage`, `normalizedUsage` or `count`.
    """

    letter: str
    filter_: None | str
    measure: CostMeasure | str

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        filter_: None | str
        filter_ = self.filter_

        measure = self.measure

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "filter": filter_,
                "measure": measure,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        letter = d.pop("letter")

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        measure = d.pop("measure")

        calculation_input = cls(
            letter=letter,
            filter_=filter_,
            measure=measure,
        )

        return calculation_input
