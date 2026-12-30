from typing import Literal

PlanLimit = Literal[
    "historyDays",
    "maxAllocationRules",
    "maxBackfillMonths",
    "maxBytesPerMonth",
    "maxConnections",
    "maxRecordsPerMonth",
    "spendCeiling",
]

KNOWN_VALUES: tuple[PlanLimit, ...] = (
    "historyDays",
    "maxAllocationRules",
    "maxBackfillMonths",
    "maxBytesPerMonth",
    "maxConnections",
    "maxRecordsPerMonth",
    "spendCeiling",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
