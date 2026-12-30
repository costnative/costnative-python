from typing import Literal

CostMeasure = Literal["cost", "count", "normalizedUsage", "usage"]

KNOWN_VALUES: tuple[CostMeasure, ...] = (
    "cost",
    "count",
    "normalizedUsage",
    "usage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
