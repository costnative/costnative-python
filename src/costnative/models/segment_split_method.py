from typing import Literal

SegmentSplitMethod = Literal["businessMetric", "even", "percent", "proportional"]

KNOWN_VALUES: tuple[SegmentSplitMethod, ...] = (
    "businessMetric",
    "even",
    "percent",
    "proportional",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
