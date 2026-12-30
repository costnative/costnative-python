from typing import Literal

SqlDialect = Literal["athena", "bigQuery", "clickHouse", "duckDb", "snowflake"]

KNOWN_VALUES: tuple[SqlDialect, ...] = (
    "athena",
    "bigQuery",
    "clickHouse",
    "duckDb",
    "snowflake",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
