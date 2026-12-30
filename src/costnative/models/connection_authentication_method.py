from typing import Literal

ConnectionAuthenticationMethod = Literal["federated", "providerDefault"]

KNOWN_VALUES: tuple[ConnectionAuthenticationMethod, ...] = (
    "federated",
    "providerDefault",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
