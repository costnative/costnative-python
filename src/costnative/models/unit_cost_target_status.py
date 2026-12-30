from typing import Literal

UnitCostTargetStatus = Literal["above", "below", "within"]

KNOWN_VALUES: tuple[UnitCostTargetStatus, ...] = (
    "above",
    "below",
    "within",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
