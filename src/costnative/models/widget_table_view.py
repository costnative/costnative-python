from typing import Literal

WidgetTableView = Literal["group", "period", "rows"]

KNOWN_VALUES: tuple[WidgetTableView, ...] = (
    "group",
    "period",
    "rows",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
