from typing import Literal

ReportRuleType = Literal["allocationRule", "costAdjustment", "segment", "virtualTag"]

KNOWN_VALUES: tuple[ReportRuleType, ...] = (
    "allocationRule",
    "costAdjustment",
    "segment",
    "virtualTag",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
