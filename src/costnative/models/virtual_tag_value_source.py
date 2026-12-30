from typing import Literal

VirtualTagValueSource = Literal["default", "providerTagKey", "rule"]

KNOWN_VALUES: tuple[VirtualTagValueSource, ...] = (
    "default",
    "providerTagKey",
    "rule",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
