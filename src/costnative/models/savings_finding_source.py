from typing import Literal

SavingsFindingSource = Literal[
    "awsCostExplorer",
    "awsCostOptimizationHub",
    "azureAdvisor",
    "azureResourceGraph",
    "billingAnalysis",
    "curated",
    "databricksUsage",
    "gcpClusterRecommender",
    "gcpRecommender",
    "gitHubCopilotSeats",
    "kubernetesAnalysis",
    "manual",
    "snowflakeUsage",
]

KNOWN_VALUES: tuple[SavingsFindingSource, ...] = (
    "awsCostExplorer",
    "awsCostOptimizationHub",
    "azureAdvisor",
    "azureResourceGraph",
    "billingAnalysis",
    "curated",
    "databricksUsage",
    "gcpClusterRecommender",
    "gcpRecommender",
    "gitHubCopilotSeats",
    "kubernetesAnalysis",
    "manual",
    "snowflakeUsage",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
