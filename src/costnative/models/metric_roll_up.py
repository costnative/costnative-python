from typing import Literal

MetricRollUp = Literal["average", "last", "maximum", "minimum", "sum"]

KNOWN_VALUES: tuple[MetricRollUp, ...] = (
    "average",
    "last",
    "maximum",
    "minimum",
    "sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
