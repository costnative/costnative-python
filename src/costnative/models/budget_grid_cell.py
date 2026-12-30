from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.spend_availability import SpendAvailability

T = TypeVar("T", bound="BudgetGridCell")


@_attrs_define
class BudgetGridCell:
    """
    Attributes:
        budget_amount (str): The row's budget for the period.
        actual_cost (None | str): The cost in the period, through today. Null for a period that has not started, when
            the cost cannot be measured, and when the token may not read costs (`viewCosts`).
        forecast_cost (None | str): What the period is forecast to have cost by its end. Only the total has one, for the
            current period and for later ones that end within six months. Null otherwise, and when the token may not read
            costs (`viewCosts`).
        forecast_lower_bound (None | str): The low end of the forecast's range. Null when there is no forecast.
        forecast_upper_bound (None | str): The high end of the forecast's range. Null when there is no forecast.
        variance (None | str): The actual cost less the budget, or the forecast less the budget where there is no actual
            cost yet. Positive is over budget. Null when there is neither.
        spend_availability (None | SpendAvailability | str): Whether the actual cost is known, in the values a budget's
            `spend_availability` has. Null for a period that has not started.
    """

    budget_amount: str
    actual_cost: None | str
    forecast_cost: None | str
    forecast_lower_bound: None | str
    forecast_upper_bound: None | str
    variance: None | str
    spend_availability: None | SpendAvailability | str

    def to_dict(self) -> dict[str, Any]:
        budget_amount = self.budget_amount

        actual_cost: None | str
        actual_cost = self.actual_cost

        forecast_cost: None | str
        forecast_cost = self.forecast_cost

        forecast_lower_bound: None | str
        forecast_lower_bound = self.forecast_lower_bound

        forecast_upper_bound: None | str
        forecast_upper_bound = self.forecast_upper_bound

        variance: None | str
        variance = self.variance

        spend_availability: None | str
        spend_availability = self.spend_availability

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "budgetAmount": budget_amount,
                "actualCost": actual_cost,
                "forecastCost": forecast_cost,
                "forecastLowerBound": forecast_lower_bound,
                "forecastUpperBound": forecast_upper_bound,
                "variance": variance,
                "spendAvailability": spend_availability,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        budget_amount = d.pop("budgetAmount")

        def _parse_actual_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        actual_cost = _parse_actual_cost(d.pop("actualCost"))

        def _parse_forecast_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        forecast_cost = _parse_forecast_cost(d.pop("forecastCost"))

        def _parse_forecast_lower_bound(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        forecast_lower_bound = _parse_forecast_lower_bound(d.pop("forecastLowerBound"))

        def _parse_forecast_upper_bound(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        forecast_upper_bound = _parse_forecast_upper_bound(d.pop("forecastUpperBound"))

        def _parse_variance(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        variance = _parse_variance(d.pop("variance"))

        def _parse_spend_availability(data: object) -> None | SpendAvailability | str:
            if data is None:
                return data
            return cast(None | SpendAvailability | str, data)

        spend_availability = _parse_spend_availability(d.pop("spendAvailability"))

        budget_grid_cell = cls(
            budget_amount=budget_amount,
            actual_cost=actual_cost,
            forecast_cost=forecast_cost,
            forecast_lower_bound=forecast_lower_bound,
            forecast_upper_bound=forecast_upper_bound,
            variance=variance,
            spend_availability=spend_availability,
        )

        return budget_grid_cell
