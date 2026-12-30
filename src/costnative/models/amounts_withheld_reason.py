from typing import Literal

AmountsWithheldReason = Literal[
    "missingCapability", "partOfConnection", "restrictedTagKey"
]

KNOWN_VALUES: tuple[AmountsWithheldReason, ...] = (
    "missingCapability",
    "partOfConnection",
    "restrictedTagKey",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
