from typing import Literal

CostAlertToDate = Literal["month", "quarter", "week"]

KNOWN_VALUES: tuple[CostAlertToDate, ...] = (
    "month",
    "quarter",
    "week",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
