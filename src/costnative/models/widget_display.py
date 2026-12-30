from typing import Literal

WidgetDisplay = Literal["changes", "chart", "kpi", "table"]

KNOWN_VALUES: tuple[WidgetDisplay, ...] = (
    "changes",
    "chart",
    "kpi",
    "table",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
