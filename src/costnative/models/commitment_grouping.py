from typing import Literal

CommitmentGrouping = Literal[
    "commitmentId", "commitmentType", "provider", "region", "serviceName", "subAccount"
]

KNOWN_VALUES: tuple[CommitmentGrouping, ...] = (
    "commitmentId",
    "commitmentType",
    "provider",
    "region",
    "serviceName",
    "subAccount",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
