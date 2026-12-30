from typing import Literal

BudgetMeasure = Literal["cost", "usage"]

KNOWN_VALUES: tuple[BudgetMeasure, ...] = (
    "cost",
    "usage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
