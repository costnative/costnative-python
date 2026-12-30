from typing import Literal

ReportScheduleBlockType = Literal[
    "alerts", "changes", "divider", "savings", "summary", "text", "topGroups"
]

KNOWN_VALUES: tuple[ReportScheduleBlockType, ...] = (
    "alerts",
    "changes",
    "divider",
    "savings",
    "summary",
    "text",
    "topGroups",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
