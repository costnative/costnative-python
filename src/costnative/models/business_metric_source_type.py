from typing import Literal

BusinessMetricSourceType = Literal["aiUsage", "connection"]

KNOWN_VALUES: tuple[BusinessMetricSourceType, ...] = (
    "aiUsage",
    "connection",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
