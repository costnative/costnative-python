from typing import Literal

DatadogMetricQueryType = Literal["ciPipelines", "metrics"]

KNOWN_VALUES: tuple[DatadogMetricQueryType, ...] = (
    "ciPipelines",
    "metrics",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
