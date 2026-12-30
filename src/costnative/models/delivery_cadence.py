from typing import Literal

DeliveryCadence = Literal[
    "daily", "hourly", "monthlyInvoice", "monthToDate", "onUpload"
]

KNOWN_VALUES: tuple[DeliveryCadence, ...] = (
    "daily",
    "hourly",
    "monthlyInvoice",
    "monthToDate",
    "onUpload",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
