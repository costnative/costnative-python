from typing import Literal

CostChangeType = Literal["added", "decreased", "increased", "removed", "unchanged"]

KNOWN_VALUES: tuple[CostChangeType, ...] = (
    "added",
    "decreased",
    "increased",
    "removed",
    "unchanged",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
