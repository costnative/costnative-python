from typing import Literal

CostRunRateMethod = Literal["sustainedDailyMean"]

KNOWN_VALUES: tuple[CostRunRateMethod, ...] = ("sustainedDailyMean",)
"""The values the API had when this package was generated. A later one arrives as any other string."""
