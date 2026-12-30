from typing import Literal

ConnectionSyncStatus = Literal["completed", "failed", "partiallyCompleted", "pending"]

KNOWN_VALUES: tuple[ConnectionSyncStatus, ...] = (
    "completed",
    "failed",
    "partiallyCompleted",
    "pending",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
