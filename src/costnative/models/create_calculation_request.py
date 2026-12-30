from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.calculation_display import CalculationDisplay
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.calculation_input_request import CalculationInputRequest


T = TypeVar("T", bound="CreateCalculationRequest")


@_attrs_define
class CreateCalculationRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the calculation in.
        name (str): The calculation's name, unique in the workspace whatever its casing. Spaces around it are removed.
            At most 200 characters.
        inputs (list[CalculationInputRequest]): The inputs of the formula, one for each letter it names. They are
            answered in the order of their letters. At most 4.
        formula (str): The formula, such as `A / (A + B)`. It has to name every input and no other. At most 200
            characters.
        description (None | str | Unset): What the calculation is for, in the words of whoever keeps it. Spaces around
            it are removed. Left out or blank, it has none. At most 500 characters.
        display (CalculationDisplay | str | Unset): How the figure is shown: as a `number` or as a `percent`, whose
            formula gives a part of 1 and whose figure is 75 for a result of 0.75. Left out, it is `number`. Default:
            'number'.
        scale (int | Unset): How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
            only 1. Left out, it is `1`. Default: 1.
    """

    workspace_id: str
    name: str
    inputs: list[CalculationInputRequest]
    formula: str
    description: None | str | Unset = UNSET
    display: CalculationDisplay | str | Unset = "number"
    scale: int | Unset = 1

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        name = self.name

        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = sent_object("inputs_item_data", inputs_item_data)

            inputs.append(inputs_item)

        formula = self.formula

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        display = self.display

        scale = self.scale

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "name": name,
                "inputs": inputs,
                "formula": formula,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if display is not UNSET:
            field_dict["display"] = display
        if scale is not UNSET:
            field_dict["scale"] = scale

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.calculation_input_request import CalculationInputRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in _inputs:
            inputs_item = CalculationInputRequest.from_dict(inputs_item_data)

            inputs.append(inputs_item)

        formula = d.pop("formula")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        display = d.pop("display", UNSET)

        scale = d.pop("scale", UNSET)

        create_calculation_request = cls(
            workspace_id=workspace_id,
            name=name,
            inputs=inputs,
            formula=formula,
            description=description,
            display=display,
            scale=scale,
        )

        return create_calculation_request
