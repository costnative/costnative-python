from typing import Literal

CostAlertSeverity = Literal["critical", "info", "warning"]

KNOWN_VALUES: tuple[CostAlertSeverity, ...] = (
    "critical",
    "info",
    "warning",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
