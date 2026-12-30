from typing import Literal

CommitmentExpiryStatus = Literal["active", "expired", "expiring", "unknown"]

KNOWN_VALUES: tuple[CommitmentExpiryStatus, ...] = (
    "active",
    "expired",
    "expiring",
    "unknown",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
