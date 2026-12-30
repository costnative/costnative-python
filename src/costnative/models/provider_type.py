from typing import Literal

ProviderType = Literal[
    "agent", "fileUpload", "metricSource", "nativeConnector", "unsupported"
]

KNOWN_VALUES: tuple[ProviderType, ...] = (
    "agent",
    "fileUpload",
    "metricSource",
    "nativeConnector",
    "unsupported",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
