from typing import Literal

AuditLogActorType = Literal[
    "anonymous", "apiToken", "costnative", "member", "partner", "system"
]

KNOWN_VALUES: tuple[AuditLogActorType, ...] = (
    "anonymous",
    "apiToken",
    "costnative",
    "member",
    "partner",
    "system",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
