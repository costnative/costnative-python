from typing import Literal

PlanCode = Literal["business", "custom", "free", "pro", "scale"]

KNOWN_VALUES: tuple[PlanCode, ...] = (
    "business",
    "custom",
    "free",
    "pro",
    "scale",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
