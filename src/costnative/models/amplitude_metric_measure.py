from typing import Literal

AmplitudeMetricMeasure = Literal["active", "new", "totals", "uniques"]

KNOWN_VALUES: tuple[AmplitudeMetricMeasure, ...] = (
    "active",
    "new",
    "totals",
    "uniques",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
