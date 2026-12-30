from typing import Literal

WorkspaceAccessLevel = Literal["canEdit", "canView", "noAccess"]

KNOWN_VALUES: tuple[WorkspaceAccessLevel, ...] = (
    "canEdit",
    "canView",
    "noAccess",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
