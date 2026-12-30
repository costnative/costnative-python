from typing import Literal

ObjectGrantPrincipalType = Literal["organization", "team", "user"]

KNOWN_VALUES: tuple[ObjectGrantPrincipalType, ...] = (
    "organization",
    "team",
    "user",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
