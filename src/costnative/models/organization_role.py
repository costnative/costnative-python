from typing import Literal

OrganizationRole = Literal["editor", "integrationOwner", "owner", "viewer"]

KNOWN_VALUES: tuple[OrganizationRole, ...] = (
    "editor",
    "integrationOwner",
    "owner",
    "viewer",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
