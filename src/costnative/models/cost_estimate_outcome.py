from typing import Literal

CostEstimateOutcome = Literal[
    "accountsStoppedReporting",
    "dataNeverCovered",
    "insufficientCoverage",
    "missingExchangeRate",
    "mixedCurrencies",
    "reconciled",
    "unmatchedResources",
]

KNOWN_VALUES: tuple[CostEstimateOutcome, ...] = (
    "accountsStoppedReporting",
    "dataNeverCovered",
    "insufficientCoverage",
    "missingExchangeRate",
    "mixedCurrencies",
    "reconciled",
    "unmatchedResources",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
