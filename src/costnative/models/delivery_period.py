from typing import Literal

DeliveryPeriod = Literal["day", "month"]

KNOWN_VALUES: tuple[DeliveryPeriod, ...] = (
    "day",
    "month",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
