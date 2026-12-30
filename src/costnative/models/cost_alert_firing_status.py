from typing import Literal

CostAlertFiringStatus = Literal["acknowledged", "open", "resolved"]

KNOWN_VALUES: tuple[CostAlertFiringStatus, ...] = (
    "acknowledged",
    "open",
    "resolved",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
