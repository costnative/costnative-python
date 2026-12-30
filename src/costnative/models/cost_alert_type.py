from typing import Literal

CostAlertType = Literal["anomaly", "cost", "tagCoverage"]

KNOWN_VALUES: tuple[CostAlertType, ...] = (
    "anomaly",
    "cost",
    "tagCoverage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
