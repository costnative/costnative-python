from typing import Literal

ChartAxis = Literal["date", "group"]

KNOWN_VALUES: tuple[ChartAxis, ...] = (
    "date",
    "group",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
