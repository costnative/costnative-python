from typing import Literal

RemediationStepType = Literal["check", "cli", "console", "manifest", "terraform"]

KNOWN_VALUES: tuple[RemediationStepType, ...] = (
    "check",
    "cli",
    "console",
    "manifest",
    "terraform",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
