from typing import Literal

MetricGranularity = Literal["day", "hour"]

KNOWN_VALUES: tuple[MetricGranularity, ...] = (
    "day",
    "hour",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
