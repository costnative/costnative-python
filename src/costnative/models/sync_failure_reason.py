from typing import Literal

SyncFailureReason = Literal[
    "collectionStopped",
    "processingFailed",
    "quotaExceeded",
    "restatementRefused",
    "throttled",
]

KNOWN_VALUES: tuple[SyncFailureReason, ...] = (
    "collectionStopped",
    "processingFailed",
    "quotaExceeded",
    "restatementRefused",
    "throttled",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
