from typing import Literal

SavingsVerificationOutcome = Literal[
    "inconclusive", "notRealized", "partial", "realized"
]

KNOWN_VALUES: tuple[SavingsVerificationOutcome, ...] = (
    "inconclusive",
    "notRealized",
    "partial",
    "realized",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
