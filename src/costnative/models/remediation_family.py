from typing import Literal

RemediationFamily = Literal[
    "awsEbs",
    "awsEc2",
    "awsLambda",
    "azureIdleResource",
    "azureVm",
    "commitment",
    "gcpCloudSql",
    "gcpCluster",
    "gcpCompute",
    "generic",
    "kubernetes",
    "offHoursSchedule",
]

KNOWN_VALUES: tuple[RemediationFamily, ...] = (
    "awsEbs",
    "awsEc2",
    "awsLambda",
    "azureIdleResource",
    "azureVm",
    "commitment",
    "gcpCloudSql",
    "gcpCluster",
    "gcpCompute",
    "generic",
    "kubernetes",
    "offHoursSchedule",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
