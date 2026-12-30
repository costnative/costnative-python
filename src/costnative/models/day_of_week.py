from typing import Literal

DayOfWeek = Literal[
    "friday", "monday", "saturday", "sunday", "thursday", "tuesday", "wednesday"
]

KNOWN_VALUES: tuple[DayOfWeek, ...] = (
    "friday",
    "monday",
    "saturday",
    "sunday",
    "thursday",
    "tuesday",
    "wednesday",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
