from typing import Literal

SyncRunStatus = Literal["completed", "failed", "partiallyCompleted"]

KNOWN_VALUES: tuple[SyncRunStatus, ...] = (
    "completed",
    "failed",
    "partiallyCompleted",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
