from typing import Literal

ChangeDirection = Literal["both", "decreases", "increases"]

KNOWN_VALUES: tuple[ChangeDirection, ...] = (
    "both",
    "decreases",
    "increases",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
