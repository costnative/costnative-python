from typing import Literal

CostEstimateResourceMatch = Literal["matched", "noCost", "unmatched"]

KNOWN_VALUES: tuple[CostEstimateResourceMatch, ...] = (
    "matched",
    "noCost",
    "unmatched",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
