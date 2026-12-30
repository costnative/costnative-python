from typing import Literal

LookupTableValueSource = Literal["default", "entry", "pattern", "tag"]

KNOWN_VALUES: tuple[LookupTableValueSource, ...] = (
    "default",
    "entry",
    "pattern",
    "tag",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
