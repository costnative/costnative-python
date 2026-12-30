from typing import Literal

SpendAvailability = Literal[
    "computed", "noUsage", "outsidePlan", "restricted", "unavailable"
]

KNOWN_VALUES: tuple[SpendAvailability, ...] = (
    "computed",
    "noUsage",
    "outsidePlan",
    "restricted",
    "unavailable",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
