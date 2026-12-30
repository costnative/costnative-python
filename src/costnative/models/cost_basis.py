from typing import Literal

CostBasis = Literal["billed", "contracted", "effective", "list"]

KNOWN_VALUES: tuple[CostBasis, ...] = (
    "billed",
    "contracted",
    "effective",
    "list",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
