from typing import Literal

ReportChangesUnavailableReason = Literal["notCompared", "notCost", "notInPlan"]

KNOWN_VALUES: tuple[ReportChangesUnavailableReason, ...] = (
    "notCompared",
    "notCost",
    "notInPlan",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
