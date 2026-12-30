from typing import Literal

CostForecastMethod = Literal["seasonalBaseline"]

KNOWN_VALUES: tuple[CostForecastMethod, ...] = ("seasonalBaseline",)
"""The values the API had when this package was generated. A later one arrives as any other string."""
