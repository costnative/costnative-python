from typing import Literal

AmplitudeMetricQueryType = Literal["event", "users"]

KNOWN_VALUES: tuple[AmplitudeMetricQueryType, ...] = (
    "event",
    "users",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
