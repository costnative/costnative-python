from typing import Literal

CollectionPauseReason = Literal["costnative", "trackedSpendAbovePlan", "unpaid"]

KNOWN_VALUES: tuple[CollectionPauseReason, ...] = (
    "costnative",
    "trackedSpendAbovePlan",
    "unpaid",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
