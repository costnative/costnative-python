from typing import Literal

SharedCostDisplay = Literal["shownOnItsOwn", "split"]

KNOWN_VALUES: tuple[SharedCostDisplay, ...] = (
    "shownOnItsOwn",
    "split",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
