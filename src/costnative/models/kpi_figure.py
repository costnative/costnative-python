from typing import Literal

KpiFigure = Literal[
    "average", "calculation", "forecast", "formula", "total", "unitCost"
]

KNOWN_VALUES: tuple[KpiFigure, ...] = (
    "average",
    "calculation",
    "forecast",
    "formula",
    "total",
    "unitCost",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
