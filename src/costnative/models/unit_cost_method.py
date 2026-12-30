from typing import Literal

UnitCostMethod = Literal["grossMargin", "metricValue", "perUnit"]

KNOWN_VALUES: tuple[UnitCostMethod, ...] = (
    "grossMargin",
    "metricValue",
    "perUnit",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
