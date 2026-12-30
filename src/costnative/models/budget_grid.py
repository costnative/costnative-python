from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.budget_grid_period import BudgetGridPeriod
    from ..models.budget_grid_row import BudgetGridRow


T = TypeVar("T", bound="BudgetGrid")


@_attrs_define
class BudgetGrid:
    """
    Attributes:
        budget_id (str): The budget's ID.
        budget_name (str): The budget's name.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        budget_version_id (None | str): The saved version whose amounts the grid shows as the budget. Null when it shows
            the budget's current amounts.
        periods (list[BudgetGridPeriod]): The periods shown, in order.
        rows (list[BudgetGridRow]): The rows: the total first, then each line sorted by its value, then everything else.
    """

    budget_id: str
    budget_name: str
    currency: str
    budget_version_id: None | str
    periods: list[BudgetGridPeriod]
    rows: list[BudgetGridRow]

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        budget_id = self.budget_id

        budget_name = self.budget_name

        currency = self.currency

        budget_version_id: None | str
        budget_version_id = self.budget_version_id

        periods = []
        for periods_item_data in self.periods:
            periods_item = sent_object("periods_item_data", periods_item_data)

            periods.append(periods_item)

        rows = []
        for rows_item_data in self.rows:
            rows_item = sent_object("rows_item_data", rows_item_data)

            rows.append(rows_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budgetId": budget_id,
                "budgetName": budget_name,
                "currency": currency,
                "budgetVersionId": budget_version_id,
                "periods": periods,
                "rows": rows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.budget_grid_period import BudgetGridPeriod
        from ..models.budget_grid_row import BudgetGridRow

        d = dict(src_dict)
        budget_id = d.pop("budgetId")

        budget_name = d.pop("budgetName")

        currency = d.pop("currency")

        def _parse_budget_version_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        budget_version_id = _parse_budget_version_id(d.pop("budgetVersionId"))

        periods = []
        _periods = d.pop("periods")
        for periods_item_data in _periods:
            periods_item = BudgetGridPeriod.from_dict(periods_item_data)

            periods.append(periods_item)

        rows = []
        _rows = d.pop("rows")
        for rows_item_data in _rows:
            rows_item = BudgetGridRow.from_dict(rows_item_data)

            rows.append(rows_item)

        budget_grid = cls(
            budget_id=budget_id,
            budget_name=budget_name,
            currency=currency,
            budget_version_id=budget_version_id,
            periods=periods,
            rows=rows,
        )

        return budget_grid
