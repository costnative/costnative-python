from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.change_direction import ChangeDirection

if TYPE_CHECKING:
    from ..models.cost_change_tree_step import CostChangeTreeStep


T = TypeVar("T", bound="CostChangeTreeNode")


@_attrs_define
class CostChangeTreeNode:
    """
    Attributes:
        direction (ChangeDirection | str): Whether the node's cost rose (`increases`) or fell (`decreases`).
        depth (int): The node's level, from 1 for the first grouping to the number of groupings.
        path (list[CostChangeTreeStep]): The node's value for each grouping down to its level, in order.
        cost (str): The cost over the window, in `currency`.
        previous_cost (str): The cost over the window before.
        change (str): The cost less the cost before. Positive is a rise.
        change_percent (float | None): The change in percent of the cost before. Null when there was no cost before.
    """

    direction: ChangeDirection | str
    depth: int
    path: list[CostChangeTreeStep]
    cost: str
    previous_cost: str
    change: str
    change_percent: float | None

    def to_dict(self) -> dict[str, Any]:
        direction = self.direction

        depth = self.depth

        path = []
        for path_item_data in self.path:
            path_item = sent_object("path_item_data", path_item_data)

            path.append(path_item)

        cost = self.cost

        previous_cost = self.previous_cost

        change = self.change

        change_percent: float | None
        change_percent = self.change_percent

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "direction": direction,
                "depth": depth,
                "path": path,
                "cost": cost,
                "previousCost": previous_cost,
                "change": change,
                "changePercent": change_percent,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_tree_step import CostChangeTreeStep

        d = dict(src_dict)
        direction = d.pop("direction")

        depth = d.pop("depth")

        path = []
        _path = d.pop("path")
        for path_item_data in _path:
            path_item = CostChangeTreeStep.from_dict(path_item_data)

            path.append(path_item)

        cost = d.pop("cost")

        previous_cost = d.pop("previousCost")

        change = d.pop("change")

        def _parse_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_percent = _parse_change_percent(d.pop("changePercent"))

        cost_change_tree_node = cls(
            direction=direction,
            depth=depth,
            path=path,
            cost=cost,
            previous_cost=previous_cost,
            change=change,
            change_percent=change_percent,
        )

        return cost_change_tree_node
