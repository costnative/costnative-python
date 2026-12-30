from typing import Literal

Granularity = Literal["cumulative", "day", "hour", "month", "quarter", "week"]

KNOWN_VALUES: tuple[Granularity, ...] = (
    "cumulative",
    "day",
    "hour",
    "month",
    "quarter",
    "week",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
