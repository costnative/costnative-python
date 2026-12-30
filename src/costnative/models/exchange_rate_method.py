from typing import Literal

ExchangeRateMethod = Literal["monthEndRate", "monthlyAverage", "transactionDate"]

KNOWN_VALUES: tuple[ExchangeRateMethod, ...] = (
    "monthEndRate",
    "monthlyAverage",
    "transactionDate",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
