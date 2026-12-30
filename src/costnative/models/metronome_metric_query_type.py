from typing import Literal

MetronomeMetricQueryType = Literal["revenue", "usage"]

KNOWN_VALUES: tuple[MetronomeMetricQueryType, ...] = (
    "revenue",
    "usage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
