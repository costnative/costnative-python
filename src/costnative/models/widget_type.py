from typing import Literal

WidgetType = Literal["budget", "costReport", "savingsView", "text"]

KNOWN_VALUES: tuple[WidgetType, ...] = (
    "budget",
    "costReport",
    "savingsView",
    "text",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
