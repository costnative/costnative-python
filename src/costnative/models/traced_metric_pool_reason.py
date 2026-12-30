from typing import Literal

TracedMetricPoolReason = Literal["beyondCap", "emptyJoinValue", "noUsage", "unmeasured"]

KNOWN_VALUES: tuple[TracedMetricPoolReason, ...] = (
    "beyondCap",
    "emptyJoinValue",
    "noUsage",
    "unmeasured",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
