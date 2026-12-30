from typing import Literal

AnomalyStatusReason = Literal["ended", "expired", "restated"]

KNOWN_VALUES: tuple[AnomalyStatusReason, ...] = (
    "ended",
    "expired",
    "restated",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
