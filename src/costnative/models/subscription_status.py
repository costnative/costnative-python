from typing import Literal

SubscriptionStatus = Literal["active", "canceled", "free", "pastDue"]

KNOWN_VALUES: tuple[SubscriptionStatus, ...] = (
    "active",
    "canceled",
    "free",
    "pastDue",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
