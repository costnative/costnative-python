from typing import Literal

CommitmentPaymentOption = Literal["allUpfront", "noUpfront", "partialUpfront"]

KNOWN_VALUES: tuple[CommitmentPaymentOption, ...] = (
    "allUpfront",
    "noUpfront",
    "partialUpfront",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
