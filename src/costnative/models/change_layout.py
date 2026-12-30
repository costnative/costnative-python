from typing import Literal

ChangeLayout = Literal["table", "tree"]

KNOWN_VALUES: tuple[ChangeLayout, ...] = (
    "table",
    "tree",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
