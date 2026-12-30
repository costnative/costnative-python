from typing import Literal

WidgetUnavailableReason = Literal["notShared", "sourceDeleted"]

KNOWN_VALUES: tuple[WidgetUnavailableReason, ...] = (
    "notShared",
    "sourceDeleted",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
