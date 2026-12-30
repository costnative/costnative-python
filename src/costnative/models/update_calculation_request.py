from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.calculation_display import CalculationDisplay
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calculation_input_request import CalculationInputRequest


T = TypeVar("T", bound="UpdateCalculationRequest")


@_attrs_define
class UpdateCalculationRequest:
    """
    Attributes:
        name (str | Unset): The calculation's name, unique in the workspace whatever its casing. Spaces around it are
            removed. Left out, it stays as it is. At most 200 characters.
        description (None | str | Unset): What the calculation is for, in the words of whoever keeps it. Spaces around
            it are removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
        inputs (list[CalculationInputRequest] | Unset): The inputs of the formula, in place of the current ones. The
            formula has to name every input and no other. They are answered in the order of their letters. Left out, they
            stay as they are. At most 4.
        formula (str | Unset): The formula, such as `A / (A + B)`. It has to name every input and no other. Left out, it
            stays as it is. At most 200 characters.
        display (CalculationDisplay | str | Unset): How the figure is shown: as a `number` or as a `percent`, whose
            formula gives a part of 1 and whose figure is 75 for a result of 0.75. Left out, it stays as it is.
        scale (int | Unset): How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
            only 1. Left out, it stays as it is.
    """

    name: str | Unset = UNSET
    description: None | str | Unset = UNSET
    inputs: list[CalculationInputRequest] | Unset = UNSET
    formula: str | Unset = UNSET
    display: CalculationDisplay | str | Unset = UNSET
    scale: int | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = sent_object("inputs_item_data", inputs_item_data)

                inputs.append(inputs_item)

        formula = self.formula

        display = self.display

        scale = self.scale

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if description is not UNSET:
            field_dict["description"] = description
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if formula is not UNSET:
            field_dict["formula"] = formula
        if display is not UNSET:
            field_dict["display"] = display
        if scale is not UNSET:
            field_dict["scale"] = scale

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.calculation_input_request import CalculationInputRequest

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        _inputs = d.pop("inputs", UNSET)
        inputs: list[CalculationInputRequest] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = CalculationInputRequest.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        formula = d.pop("formula", UNSET)

        display = d.pop("display", UNSET)

        scale = d.pop("scale", UNSET)

        update_calculation_request = cls(
            name=name,
            description=description,
            inputs=inputs,
            formula=formula,
            display=display,
            scale=scale,
        )

        return update_calculation_request
