from typing import Literal

SavingsFindingRating = Literal["high", "low", "medium"]

KNOWN_VALUES: tuple[SavingsFindingRating, ...] = (
    "high",
    "low",
    "medium",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
