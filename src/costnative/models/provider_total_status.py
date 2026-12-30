from typing import Literal

ProviderTotalStatus = Literal[
    "agrees", "differs", "noData", "noProviderTotal", "notCompared"
]

KNOWN_VALUES: tuple[ProviderTotalStatus, ...] = (
    "agrees",
    "differs",
    "noData",
    "noProviderTotal",
    "notCompared",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
