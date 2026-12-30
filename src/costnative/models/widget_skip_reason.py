from typing import Literal

WidgetSkipReason = Literal["sourceDeleted"]

KNOWN_VALUES: tuple[WidgetSkipReason, ...] = ("sourceDeleted",)
"""The values the API had when this package was generated. A later one arrives as any other string."""
