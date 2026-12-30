from typing import Literal

TsugaMetricTimeAggregate = Literal["avg", "last", "max", "min", "sum"]

KNOWN_VALUES: tuple[TsugaMetricTimeAggregate, ...] = (
    "avg",
    "last",
    "max",
    "min",
    "sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
