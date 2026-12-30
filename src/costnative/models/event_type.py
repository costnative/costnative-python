from typing import Literal

EventType = Literal[
    "anomaly",
    "anomaly_status",
    "budget_alert",
    "commitment_expiry",
    "connection_health",
    "connection_imported",
    "connection_stale",
    "cost_alert",
    "cost_alert_not_evaluated",
    "cost_alert_recovered",
    "credit_runway",
    "savings_finding_status",
    "subscription_status",
    "tracked_spend_above_plan",
]

KNOWN_VALUES: tuple[EventType, ...] = (
    "anomaly",
    "anomaly_status",
    "budget_alert",
    "commitment_expiry",
    "connection_health",
    "connection_imported",
    "connection_stale",
    "cost_alert",
    "cost_alert_not_evaluated",
    "cost_alert_recovered",
    "credit_runway",
    "savings_finding_status",
    "subscription_status",
    "tracked_spend_above_plan",
)
"""The values the API had when this package was generated. A later one arrives as any other string."""
