from typing import Literal

BudgetIntervalUnit = Literal["day", "month", "week", "year"]

KNOWN_VALUES: tuple[BudgetIntervalUnit, ...] = (
    "day",
    "month",
    "week",
    "year",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
