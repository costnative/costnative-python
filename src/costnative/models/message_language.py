from typing import Literal

MessageLanguage = Literal["de", "en"]

KNOWN_VALUES: tuple[MessageLanguage, ...] = (
    "de",
    "en",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
