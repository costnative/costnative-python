from typing import Literal

CostChangePart = Literal["move", "new", "rate", "rateWithUsage", "usage"]

KNOWN_VALUES: tuple[CostChangePart, ...] = (
    "move",
    "new",
    "rate",
    "rateWithUsage",
    "usage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
