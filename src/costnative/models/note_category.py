from typing import Literal

NoteCategory = Literal["business", "provider", "technical"]

KNOWN_VALUES: tuple[NoteCategory, ...] = (
    "business",
    "provider",
    "technical",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
