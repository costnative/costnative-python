from typing import Literal

AwsMetricFunction = Literal["AVG", "COUNT", "MAX", "MIN", "SUM"]

KNOWN_VALUES: tuple[AwsMetricFunction, ...] = (
    "AVG",
    "COUNT",
    "MAX",
    "MIN",
    "SUM",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
