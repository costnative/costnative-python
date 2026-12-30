from typing import Literal

ChangeEventType = Literal[
    "commitmentEnded", "commitmentStarted", "deployment", "pullRequestMerged"
]

KNOWN_VALUES: tuple[ChangeEventType, ...] = (
    "commitmentEnded",
    "commitmentStarted",
    "deployment",
    "pullRequestMerged",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
