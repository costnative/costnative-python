from typing import Literal

LangfuseMetricFeature = Literal["promptName", "tag", "traceName"]

KNOWN_VALUES: tuple[LangfuseMetricFeature, ...] = (
    "promptName",
    "tag",
    "traceName",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
