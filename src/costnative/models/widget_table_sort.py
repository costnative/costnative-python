from typing import Literal

WidgetTableSort = Literal["change", "changePercent", "cost", "name"]

KNOWN_VALUES: tuple[WidgetTableSort, ...] = (
    "change",
    "changePercent",
    "cost",
    "name",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
