from typing import Literal

MetricGapFill = Literal["carryForward", "none", "zero"]

KNOWN_VALUES: tuple[MetricGapFill, ...] = (
    "carryForward",
    "none",
    "zero",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
