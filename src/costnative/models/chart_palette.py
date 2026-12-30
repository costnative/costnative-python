from typing import Literal

ChartPalette = Literal["default", "monochrome", "muted", "vivid"]

KNOWN_VALUES: tuple[ChartPalette, ...] = (
    "default",
    "monochrome",
    "muted",
    "vivid",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
