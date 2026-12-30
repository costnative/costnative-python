from typing import Literal

MetricSourceAggregation = Literal["average", "count", "maximum", "minimum", "sum"]

KNOWN_VALUES: tuple[MetricSourceAggregation, ...] = (
    "average",
    "count",
    "maximum",
    "minimum",
    "sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
