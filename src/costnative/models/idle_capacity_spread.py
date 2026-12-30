from typing import Literal

IdleCapacitySpread = Literal["byCluster", "byNode", "off"]

KNOWN_VALUES: tuple[IdleCapacitySpread, ...] = (
    "byCluster",
    "byNode",
    "off",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
