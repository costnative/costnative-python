from typing import Literal

InvitationEmailStatus = Literal["failed", "sent"]

KNOWN_VALUES: tuple[InvitationEmailStatus, ...] = (
    "failed",
    "sent",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
