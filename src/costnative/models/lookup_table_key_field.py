from typing import Literal

LookupTableKeyField = Literal[
    "billingAccount",
    "cluster",
    "namespace",
    "region",
    "resourceGroup",
    "serviceCategory",
    "serviceName",
    "subAccount",
    "tag",
]

KNOWN_VALUES: tuple[LookupTableKeyField, ...] = (
    "billingAccount",
    "cluster",
    "namespace",
    "region",
    "resourceGroup",
    "serviceCategory",
    "serviceName",
    "subAccount",
    "tag",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
