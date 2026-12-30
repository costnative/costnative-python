from typing import Literal

TeamRole = Literal["editor", "viewer"]

KNOWN_VALUES: tuple[TeamRole, ...] = (
    "editor",
    "viewer",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
