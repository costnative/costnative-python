from typing import Literal

CommitmentDiscountPlacement = Literal["asApplied", "spread"]

KNOWN_VALUES: tuple[CommitmentDiscountPlacement, ...] = (
    "asApplied",
    "spread",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
