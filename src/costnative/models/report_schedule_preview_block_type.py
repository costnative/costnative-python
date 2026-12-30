from typing import Literal

ReportSchedulePreviewBlockType = Literal[
    "alerts", "changes", "divider", "savings", "summary", "text", "topGroups", "widget"
]

KNOWN_VALUES: tuple[ReportSchedulePreviewBlockType, ...] = (
    "alerts",
    "changes",
    "divider",
    "savings",
    "summary",
    "text",
    "topGroups",
    "widget",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
