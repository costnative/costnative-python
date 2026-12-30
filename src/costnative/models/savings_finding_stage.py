from typing import Literal

SavingsFindingStage = Literal["closed", "inProgress", "toReview", "verified"]

KNOWN_VALUES: tuple[SavingsFindingStage, ...] = (
    "closed",
    "inProgress",
    "toReview",
    "verified",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
