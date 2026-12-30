from typing import Literal

GcpMetricQueryType = Literal["promql", "timeSeries"]

KNOWN_VALUES: tuple[GcpMetricQueryType, ...] = (
    "promql",
    "timeSeries",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
