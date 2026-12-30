from typing import Literal

CostEstimateStatus = Literal[
    "applied", "expired", "inconclusive", "proposed", "reconciled"
]

KNOWN_VALUES: tuple[CostEstimateStatus, ...] = (
    "applied",
    "expired",
    "inconclusive",
    "proposed",
    "reconciled",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
