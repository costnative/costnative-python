from typing import Literal

CalculationDisplay = Literal["number", "percent"]

KNOWN_VALUES: tuple[CalculationDisplay, ...] = (
    "number",
    "percent",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
