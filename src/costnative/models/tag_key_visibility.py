from typing import Literal

TagKeyVisibility = Literal["hidden", "preferred", "shown"]

KNOWN_VALUES: tuple[TagKeyVisibility, ...] = (
    "hidden",
    "preferred",
    "shown",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
