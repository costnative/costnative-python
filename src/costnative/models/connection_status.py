from typing import Literal

ConnectionStatus = Literal[
    "active", "connecting", "disabled", "error", "pending", "syncing"
]

KNOWN_VALUES: tuple[ConnectionStatus, ...] = (
    "active",
    "connecting",
    "disabled",
    "error",
    "pending",
    "syncing",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
