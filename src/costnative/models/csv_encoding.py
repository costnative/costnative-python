from typing import Literal

CsvEncoding = Literal["utf-8", "windows-1252"]

KNOWN_VALUES: tuple[CsvEncoding, ...] = (
    "utf-8",
    "windows-1252",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
