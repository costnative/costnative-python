from typing import Literal

CostEstimateChange = Literal["create", "delete", "replace", "update"]

KNOWN_VALUES: tuple[CostEstimateChange, ...] = (
    "create",
    "delete",
    "replace",
    "update",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
