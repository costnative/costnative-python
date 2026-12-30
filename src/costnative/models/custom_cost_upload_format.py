from typing import Literal

CustomCostUploadFormat = Literal[
    "eInvoice", "focusCsv", "hetznerStatement", "mappedCsv"
]

KNOWN_VALUES: tuple[CustomCostUploadFormat, ...] = (
    "eInvoice",
    "focusCsv",
    "hetznerStatement",
    "mappedCsv",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
