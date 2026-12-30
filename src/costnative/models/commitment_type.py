from typing import Literal

CommitmentType = Literal[
    "committedUseDiscount", "consumptionCommitment", "reservation", "savingsPlan"
]

KNOWN_VALUES: tuple[CommitmentType, ...] = (
    "committedUseDiscount",
    "consumptionCommitment",
    "reservation",
    "savingsPlan",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
