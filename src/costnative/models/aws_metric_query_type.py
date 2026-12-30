from typing import Literal

AwsMetricQueryType = Literal["insights", "metric"]

KNOWN_VALUES: tuple[AwsMetricQueryType, ...] = (
    "insights",
    "metric",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
