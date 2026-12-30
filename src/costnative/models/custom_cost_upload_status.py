from typing import Literal

CustomCostUploadStatus = Literal[
    "completed", "failed", "partiallyCompleted", "pending", "running"
]

KNOWN_VALUES: tuple[CustomCostUploadStatus, ...] = (
    "completed",
    "failed",
    "partiallyCompleted",
    "pending",
    "running",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
