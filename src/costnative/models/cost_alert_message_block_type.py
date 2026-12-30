from typing import Literal

CostAlertMessageBlockType = Literal["changes", "topGroups"]

KNOWN_VALUES: tuple[CostAlertMessageBlockType, ...] = (
    "changes",
    "topGroups",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
