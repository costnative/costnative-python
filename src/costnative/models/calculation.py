from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object
from ..models.calculation_display import CalculationDisplay

if TYPE_CHECKING:
    from ..models.calculation_input import CalculationInput


T = TypeVar("T", bound="Calculation")


@_attrs_define
class Calculation:
    """
    Attributes:
        id (str): The calculation's ID.
        workspace_id (str): The workspace the calculation is in.
        name (str): The calculation's name.
        description (None | str): What the calculation is for, in the words of whoever keeps it. Null when it has none.
        inputs (list[CalculationInput]): The inputs of the formula, in the order of their letters.
        formula (str): The formula, such as `A / (A + B)`. Its letters name the inputs.
        display (CalculationDisplay | str): How the figure is shown: as a `number`, or as a `percent`, whose formula
            gives a part of 1, so a result of 0.75 is answered as `75`.
        scale (int): How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. Always `1` for a `percent`.
        created_at (datetime.datetime): When the calculation was created.
        updated_at (datetime.datetime | None): When the calculation last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    name: str
    description: None | str
    inputs: list[CalculationInput]
    formula: str
    display: CalculationDisplay | str
    scale: int
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        name = self.name

        description: None | str
        description = self.description

        inputs = []
        for inputs_item_data in self.inputs:
            inputs_item = sent_object("inputs_item_data", inputs_item_data)

            inputs.append(inputs_item)

        formula = self.formula

        display = self.display

        scale = self.scale

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "name": name,
                "description": description,
                "inputs": inputs,
                "formula": formula,
                "display": display,
                "scale": scale,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.calculation_input import CalculationInput

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        inputs = []
        _inputs = d.pop("inputs")
        for inputs_item_data in _inputs:
            inputs_item = CalculationInput.from_dict(inputs_item_data)

            inputs.append(inputs_item)

        formula = d.pop("formula")

        display = d.pop("display")

        scale = d.pop("scale")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        calculation = cls(
            id=id,
            workspace_id=workspace_id,
            name=name,
            description=description,
            inputs=inputs,
            formula=formula,
            display=display,
            scale=scale,
            created_at=created_at,
            updated_at=updated_at,
        )

        return calculation
