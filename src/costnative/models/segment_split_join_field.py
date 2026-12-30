from typing import Literal

SegmentSplitJoinField = Literal[
    "billingAccount",
    "cluster",
    "namespace",
    "nodePool",
    "region",
    "resourceGroup",
    "serviceCategory",
    "serviceName",
    "subAccount",
    "tag",
    "usageUnit",
    "workload",
]

KNOWN_VALUES: tuple[SegmentSplitJoinField, ...] = (
    "billingAccount",
    "cluster",
    "namespace",
    "nodePool",
    "region",
    "resourceGroup",
    "serviceCategory",
    "serviceName",
    "subAccount",
    "tag",
    "usageUnit",
    "workload",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
