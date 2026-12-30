from typing import Literal

BusinessMetricSourceStatus = Literal["current", "failed", "pending"]

KNOWN_VALUES: tuple[BusinessMetricSourceStatus, ...] = (
    "current",
    "failed",
    "pending",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
