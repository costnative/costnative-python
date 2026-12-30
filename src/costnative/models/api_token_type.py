from typing import Literal

ApiTokenType = Literal["cluster", "organization", "workspace"]

KNOWN_VALUES: tuple[ApiTokenType, ...] = (
    "cluster",
    "organization",
    "workspace",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
