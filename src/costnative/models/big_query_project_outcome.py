from typing import Literal

BigQueryProjectOutcome = Literal["collected", "notConfigured", "refused"]

KNOWN_VALUES: tuple[BigQueryProjectOutcome, ...] = (
    "collected",
    "notConfigured",
    "refused",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
