from typing import Literal

ReportSeriesType = Literal["budget", "businessMetric", "cost"]

KNOWN_VALUES: tuple[ReportSeriesType, ...] = (
    "budget",
    "businessMetric",
    "cost",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
