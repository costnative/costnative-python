from typing import Literal

TeamVisibility = Literal["members", "organization"]

KNOWN_VALUES: tuple[TeamVisibility, ...] = (
    "members",
    "organization",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
