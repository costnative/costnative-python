from typing import Literal

CustomCostErrorCode = Literal[
    "conflicting_lines",
    "custom_cost_upload_missing_mapped_columns",
    "custom_cost_upload_missing_required_columns",
    "invalid_value",
]

KNOWN_VALUES: tuple[CustomCostErrorCode, ...] = (
    "conflicting_lines",
    "custom_cost_upload_missing_mapped_columns",
    "custom_cost_upload_missing_required_columns",
    "invalid_value",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
