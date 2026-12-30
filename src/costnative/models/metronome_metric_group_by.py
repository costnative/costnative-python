from typing import Literal

MetronomeMetricGroupBy = Literal["customer"]

KNOWN_VALUES: tuple[MetronomeMetricGroupBy, ...] = ("customer",)
"""The values the API had when this package was generated. A later one arrives as any other string."""
