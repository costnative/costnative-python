from typing import Literal

TsugaMetricSignal = Literal["logs", "metrics", "traces"]

KNOWN_VALUES: tuple[TsugaMetricSignal, ...] = (
    "logs",
    "metrics",
    "traces",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
