from typing import Literal

SavingsFindingStatus = Literal[
    "accepted", "declined", "implemented", "open", "verified", "withdrawn"
]

KNOWN_VALUES: tuple[SavingsFindingStatus, ...] = (
    "accepted",
    "declined",
    "implemented",
    "open",
    "verified",
    "withdrawn",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
