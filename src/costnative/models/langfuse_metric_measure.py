from typing import Literal

LangfuseMetricMeasure = Literal["cost", "tokens"]

KNOWN_VALUES: tuple[LangfuseMetricMeasure, ...] = (
    "cost",
    "tokens",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
