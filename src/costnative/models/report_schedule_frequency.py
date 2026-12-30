from typing import Literal

ReportScheduleFrequency = Literal["daily", "monthly", "onDemand", "weekdays", "weekly"]

KNOWN_VALUES: tuple[ReportScheduleFrequency, ...] = (
    "daily",
    "monthly",
    "onDemand",
    "weekdays",
    "weekly",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
