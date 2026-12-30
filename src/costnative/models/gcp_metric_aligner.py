from typing import Literal

GcpMetricAligner = Literal["count", "delta", "max", "mean", "min", "sum"]

KNOWN_VALUES: tuple[GcpMetricAligner, ...] = (
    "count",
    "delta",
    "max",
    "mean",
    "min",
    "sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
