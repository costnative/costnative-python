from typing import Literal

ComparisonMode = Literal["custom", "none", "previousPeriod", "samePeriodLastYear"]

KNOWN_VALUES: tuple[ComparisonMode, ...] = (
    "custom",
    "none",
    "previousPeriod",
    "samePeriodLastYear",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
