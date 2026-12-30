from typing import Literal

BillingInterval = Literal["month", "year"]

KNOWN_VALUES: tuple[BillingInterval, ...] = (
    "month",
    "year",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
