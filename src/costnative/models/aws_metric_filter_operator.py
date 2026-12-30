from typing import Literal

AwsMetricFilterOperator = Literal["!=", "="]

KNOWN_VALUES: tuple[AwsMetricFilterOperator, ...] = (
    "!=",
    "=",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
