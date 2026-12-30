from typing import Literal

ChartType = Literal["area", "bar", "line", "pie", "stackedBar", "table", "waterfall"]

KNOWN_VALUES: tuple[ChartType, ...] = (
    "area",
    "bar",
    "line",
    "pie",
    "stackedBar",
    "table",
    "waterfall",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
