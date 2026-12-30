from typing import Literal

SavingsFindingType = Literal[
    "commitmentPurchase",
    "dataTransfer",
    "extendedSupport",
    "generational",
    "idle",
    "other",
    "pricingTier",
    "rightsizing",
    "storage",
]

KNOWN_VALUES: tuple[SavingsFindingType, ...] = (
    "commitmentPurchase",
    "dataTransfer",
    "extendedSupport",
    "generational",
    "idle",
    "other",
    "pricingTier",
    "rightsizing",
    "storage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
