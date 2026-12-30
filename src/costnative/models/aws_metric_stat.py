from typing import Literal

AwsMetricStat = Literal["Average", "Maximum", "Minimum", "SampleCount", "Sum"]

KNOWN_VALUES: tuple[AwsMetricStat, ...] = (
    "Average",
    "Maximum",
    "Minimum",
    "SampleCount",
    "Sum",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
