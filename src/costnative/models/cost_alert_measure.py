from typing import Literal

CostAlertMeasure = Literal[
    "commitmentCoverage", "cost", "grossMargin", "unitCost", "usage"
]

KNOWN_VALUES: tuple[CostAlertMeasure, ...] = (
    "commitmentCoverage",
    "cost",
    "grossMargin",
    "unitCost",
    "usage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
