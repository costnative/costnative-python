from typing import Literal

ObjectAccessLevel = Literal["canEdit", "canManage", "canView"]

KNOWN_VALUES: tuple[ObjectAccessLevel, ...] = (
    "canEdit",
    "canManage",
    "canView",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
