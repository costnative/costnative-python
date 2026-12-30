from typing import Literal

CostAlertNotEvaluatedReason = Literal[
    "currencyNotConvertible",
    "filterTooLarge",
    "historyTooShort",
    "metricDeleted",
    "metricHasNoValue",
    "newValuesNotRead",
    "noEligibleCost",
    "noUsageInUnit",
    "scopeUnresolved",
    "tooManyRows",
]

KNOWN_VALUES: tuple[CostAlertNotEvaluatedReason, ...] = (
    "currencyNotConvertible",
    "filterTooLarge",
    "historyTooShort",
    "metricDeleted",
    "metricHasNoValue",
    "newValuesNotRead",
    "noEligibleCost",
    "noUsageInUnit",
    "scopeUnresolved",
    "tooManyRows",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
