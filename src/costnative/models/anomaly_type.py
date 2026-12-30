from typing import Literal

AnomalyType = Literal["lastingIncrease", "newSpend", "spike"]

KNOWN_VALUES: tuple[AnomalyType, ...] = (
    "lastingIncrease",
    "newSpend",
    "spike",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
