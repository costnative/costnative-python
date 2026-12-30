from typing import Literal

BudgetStatus = Literal["atRisk", "ended", "notStarted", "onTrack", "over", "unknown"]

KNOWN_VALUES: tuple[BudgetStatus, ...] = (
    "atRisk",
    "ended",
    "notStarted",
    "onTrack",
    "over",
    "unknown",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
