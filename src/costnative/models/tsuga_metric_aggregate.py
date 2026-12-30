from typing import Literal

TsugaMetricAggregate = Literal[
    "average", "count", "max", "min", "percentile", "sum", "uniqueCount"
]

KNOWN_VALUES: tuple[TsugaMetricAggregate, ...] = (
    "average",
    "count",
    "max",
    "min",
    "percentile",
    "sum",
    "uniqueCount",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
