from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.budget_period import BudgetPeriod
    from ..models.budget_version_line import BudgetVersionLine


T = TypeVar("T", bound="BudgetVersionDetail")


@_attrs_define
class BudgetVersionDetail:
    """
    Attributes:
        id (str): The version's ID.
        name (str): The version's name.
        is_active (bool): Whether it is the version in use. A change to the budget's amounts then changes the version
            too.
        created_at (datetime.datetime): When the version was saved.
        periods (list[BudgetPeriod]): The amount the version keeps for each period, in order.
        lines (list[BudgetVersionLine]): The amounts the version keeps for the budget's lines, sorted by value. Empty
            when it keeps none. A line the budget no longer has is not in it.
    """

    id: str
    name: str
    is_active: bool
    created_at: datetime.datetime
    periods: list[BudgetPeriod]
    lines: list[BudgetVersionLine]

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        is_active = self.is_active

        created_at = sent_instant("created_at", self.created_at)

        periods = []
        for periods_item_data in self.periods:
            periods_item = sent_object("periods_item_data", periods_item_data)

            periods.append(periods_item)

        lines = []
        for lines_item_data in self.lines:
            lines_item = sent_object("lines_item_data", lines_item_data)

            lines.append(lines_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "isActive": is_active,
                "createdAt": created_at,
                "periods": periods,
                "lines": lines,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_period import BudgetPeriod
        from ..models.budget_version_line import BudgetVersionLine

        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        is_active = d.pop("isActive")

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        periods = []
        _periods = d.pop("periods")
        for periods_item_data in _periods:
            periods_item = BudgetPeriod.from_dict(periods_item_data)

            periods.append(periods_item)

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = BudgetVersionLine.from_dict(lines_item_data)

            lines.append(lines_item)

        budget_version_detail = cls(
            id=id,
            name=name,
            is_active=is_active,
            created_at=created_at,
            periods=periods,
            lines=lines,
        )

        return budget_version_detail
