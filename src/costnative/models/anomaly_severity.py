from typing import Literal

AnomalySeverity = Literal["critical", "high", "low", "medium"]

KNOWN_VALUES: tuple[AnomalySeverity, ...] = (
    "critical",
    "high",
    "low",
    "medium",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
