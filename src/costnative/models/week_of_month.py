from typing import Literal

WeekOfMonth = Literal["first", "fourth", "last", "second", "third"]

KNOWN_VALUES: tuple[WeekOfMonth, ...] = (
    "first",
    "fourth",
    "last",
    "second",
    "third",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
