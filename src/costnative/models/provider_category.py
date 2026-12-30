from typing import Literal

ProviderCategory = Literal["cloud", "custom", "platform", "saas"]

KNOWN_VALUES: tuple[ProviderCategory, ...] = (
    "cloud",
    "custom",
    "platform",
    "saas",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
