from typing import Literal

PlanFeature = Literal[
    "apiTokens",
    "auditExport",
    "bucketExport",
    "changeInvestigation",
    "curatedSavings",
    "dataProcessingAgreement",
    "emailChannel",
    "exchangeRatePolicy",
    "invoiceReconciliation",
    "issueTrackers",
    "savingsVerification",
    "shareLinks",
    "slackChannel",
    "sso",
    "teamsChannel",
    "webhookChannel",
]

KNOWN_VALUES: tuple[PlanFeature, ...] = (
    "apiTokens",
    "auditExport",
    "bucketExport",
    "changeInvestigation",
    "curatedSavings",
    "dataProcessingAgreement",
    "emailChannel",
    "exchangeRatePolicy",
    "invoiceReconciliation",
    "issueTrackers",
    "savingsVerification",
    "shareLinks",
    "slackChannel",
    "sso",
    "teamsChannel",
    "webhookChannel",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
