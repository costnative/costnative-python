from typing import Literal

NoteSource = Literal["budgetAlert", "costAlert", "manual"]

KNOWN_VALUES: tuple[NoteSource, ...] = (
    "budgetAlert",
    "costAlert",
    "manual",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
