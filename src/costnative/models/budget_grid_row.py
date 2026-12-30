from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.budget_grid_row_type import BudgetGridRowType

if TYPE_CHECKING:
    from ..models.budget_grid_cell import BudgetGridCell


T = TypeVar("T", bound="BudgetGridRow")


@_attrs_define
class BudgetGridRow:
    """
    Attributes:
        type_ (BudgetGridRowType | str): What the row is for: the `total`, one `line`, or `everythingElse`, the cost no
            line names.
        value (None | str): The value of the split the line is for. Null for the total and for everything else.
        team_id (None | str): The team that answers for the line. Null when there is none, and for the total and
            everything else.
        cells (list[BudgetGridCell]): The row's figures, one for each of the grid's `periods` in the same order.
    """

    type_: BudgetGridRowType | str
    value: None | str
    team_id: None | str
    cells: list[BudgetGridCell]

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        value: None | str
        value = self.value

        team_id: None | str
        team_id = self.team_id

        cells = []
        for cells_item_data in self.cells:
            cells_item = sent_object("cells_item_data", cells_item_data)

            cells.append(cells_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "value": value,
                "teamId": team_id,
                "cells": cells,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_grid_cell import BudgetGridCell

        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))

        def _parse_team_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_id = _parse_team_id(d.pop("teamId"))

        cells = []
        _cells = d.pop("cells")
        for cells_item_data in _cells:
            cells_item = BudgetGridCell.from_dict(cells_item_data)

            cells.append(cells_item)

        budget_grid_row = cls(
            type_=type_,
            value=value,
            team_id=team_id,
            cells=cells,
        )

        return budget_grid_row
