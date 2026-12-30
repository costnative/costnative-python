from typing import Literal

CsvDateFormat = Literal[
    "dd.MM.yyyy",
    "dd/MM/yyyy",
    "iso8601",
    "MM/dd/yyyy",
    "yyyy-MM-dd",
    "yyyy/MM/dd",
    "yyyyMMdd",
]

KNOWN_VALUES: tuple[CsvDateFormat, ...] = (
    "dd.MM.yyyy",
    "dd/MM/yyyy",
    "iso8601",
    "MM/dd/yyyy",
    "yyyy-MM-dd",
    "yyyy/MM/dd",
    "yyyyMMdd",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
