from typing import Literal

SortDirection = Literal["ascending", "descending"]

KNOWN_VALUES: tuple[SortDirection, ...] = (
    "ascending",
    "descending",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
