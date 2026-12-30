from typing import Literal

EInvoiceType = Literal["correctedInvoice", "creditNote", "invoice"]

KNOWN_VALUES: tuple[EInvoiceType, ...] = (
    "correctedInvoice",
    "creditNote",
    "invoice",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
