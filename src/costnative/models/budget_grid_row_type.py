from typing import Literal

BudgetGridRowType = Literal["everythingElse", "line", "total"]

KNOWN_VALUES: tuple[BudgetGridRowType, ...] = (
    "everythingElse",
    "line",
    "total",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
