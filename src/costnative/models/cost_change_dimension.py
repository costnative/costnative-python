from typing import Literal

CostChangeDimension = Literal["resourceName", "segment", "serviceName", "subAccount"]

KNOWN_VALUES: tuple[CostChangeDimension, ...] = (
    "resourceName",
    "segment",
    "serviceName",
    "subAccount",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
