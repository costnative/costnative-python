from typing import Literal

BusinessMetricSourceErrorCode = Literal[
    "answer_unreadable",
    "connection_refused",
    "label_not_a_column",
    "query_refused",
    "query_unreadable",
    "read_failed",
    "scope_missing",
    "source_missing",
    "throttled",
    "too_many_values",
    "unavailable",
    "value_cap",
    "value_refused",
]

KNOWN_VALUES: tuple[BusinessMetricSourceErrorCode, ...] = (
    "answer_unreadable",
    "connection_refused",
    "label_not_a_column",
    "query_refused",
    "query_unreadable",
    "read_failed",
    "scope_missing",
    "source_missing",
    "throttled",
    "too_many_values",
    "unavailable",
    "value_cap",
    "value_refused",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
