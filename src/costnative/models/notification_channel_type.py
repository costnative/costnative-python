from typing import Literal

NotificationChannelType = Literal["email", "slack", "teams", "webhook"]

KNOWN_VALUES: tuple[NotificationChannelType, ...] = (
    "email",
    "slack",
    "teams",
    "webhook",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
