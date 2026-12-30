from typing import Literal

ChartValues = Literal["amount", "percentOfTotal"]

KNOWN_VALUES: tuple[ChartValues, ...] = (
    "amount",
    "percentOfTotal",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
