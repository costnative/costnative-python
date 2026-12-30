from typing import Literal

CostAlertStatus = Literal["armed", "firing", "paused", "withheld"]

KNOWN_VALUES: tuple[CostAlertStatus, ...] = (
    "armed",
    "firing",
    "paused",
    "withheld",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
