from typing import Literal

NotCollectingReason = Literal["automaticSyncOffInWorkspaces", "connectionLimit"]

KNOWN_VALUES: tuple[NotCollectingReason, ...] = (
    "automaticSyncOffInWorkspaces",
    "connectionLimit",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
