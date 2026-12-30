from typing import Literal

UserStatus = Literal["active", "invited", "removed", "suspended"]

KNOWN_VALUES: tuple[UserStatus, ...] = (
    "active",
    "invited",
    "removed",
    "suspended",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
