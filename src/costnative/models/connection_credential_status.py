from typing import Literal

ConnectionCredentialStatus = Literal["degraded", "failed", "unchecked", "working"]

KNOWN_VALUES: tuple[ConnectionCredentialStatus, ...] = (
    "degraded",
    "failed",
    "unchecked",
    "working",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
