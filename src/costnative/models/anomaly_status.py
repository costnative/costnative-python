from typing import Literal

AnomalyStatus = Literal["acknowledged", "archived", "ignored", "open"]

KNOWN_VALUES: tuple[AnomalyStatus, ...] = (
    "acknowledged",
    "archived",
    "ignored",
    "open",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
