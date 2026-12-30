from typing import Literal

GcpMetricReducer = Literal["count", "max", "mean", "min", "sum"]

KNOWN_VALUES: tuple[GcpMetricReducer, ...] = (
    "count",
    "max",
    "mean",
    "min",
    "sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
