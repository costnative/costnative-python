from typing import Literal

BudgetAlertBasis = Literal["actual", "forecast"]

KNOWN_VALUES: tuple[BudgetAlertBasis, ...] = (
    "actual",
    "forecast",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
