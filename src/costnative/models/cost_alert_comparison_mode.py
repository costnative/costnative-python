from typing import Literal

CostAlertComparisonMode = Literal[
    "filter", "none", "previousPeriod", "sameDayLastMonth", "shiftDays"
]

KNOWN_VALUES: tuple[CostAlertComparisonMode, ...] = (
    "filter",
    "none",
    "previousPeriod",
    "sameDayLastMonth",
    "shiftDays",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
