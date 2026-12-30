from typing import Literal

BigQueryLiveJobOutcome = Literal["notFound", "off", "read", "refused", "unavailable"]

KNOWN_VALUES: tuple[BigQueryLiveJobOutcome, ...] = (
    "notFound",
    "off",
    "read",
    "refused",
    "unavailable",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
