from typing import Literal

NotificationDeliveryStatus = Literal[
    "completed", "failed", "pending", "running", "skipped"
]

KNOWN_VALUES: tuple[NotificationDeliveryStatus, ...] = (
    "completed",
    "failed",
    "pending",
    "running",
    "skipped",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
