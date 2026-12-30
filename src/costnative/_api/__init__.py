"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncBase, SyncBase
from .ai_usage import AiUsageResource, AsyncAiUsageResource
from .allocation import AllocationResource, AsyncAllocationResource
from .allocation_rules import AllocationRulesResource, AsyncAllocationRulesResource
from .anomalies import AnomaliesResource, AsyncAnomaliesResource
from .audit_logs import AsyncAuditLogsResource, AuditLogsResource
from .bigquery import AsyncBigqueryResource, BigqueryResource
from .billed_resources import AsyncBilledResourcesResource, BilledResourcesResource
from .budgets import AsyncBudgetsResource, BudgetsResource
from .business_metrics import AsyncBusinessMetricsResource, BusinessMetricsResource
from .calculations import AsyncCalculationsResource, CalculationsResource
from .change_events import AsyncChangeEventsResource, ChangeEventsResource
from .commitments import AsyncCommitmentsResource, CommitmentsResource
from .connections import AsyncConnectionsResource, ConnectionsResource
from .cost_adjustments import AsyncCostAdjustmentsResource, CostAdjustmentsResource
from .cost_alerts import AsyncCostAlertsResource, CostAlertsResource
from .cost_estimates import AsyncCostEstimatesResource, CostEstimatesResource
from .cost_filters import AsyncCostFiltersResource, CostFiltersResource
from .cost_reports import AsyncCostReportsResource, CostReportsResource
from .costs import AsyncCostsResource, CostsResource
from .currencies import AsyncCurrenciesResource, CurrenciesResource
from .dashboards import AsyncDashboardsResource, DashboardsResource
from .data_processing_agreement import (
    AsyncDataProcessingAgreementResource,
    DataProcessingAgreementResource,
)
from .events import AsyncEventsResource, EventsResource
from .exchange_rates import AsyncExchangeRatesResource, ExchangeRatesResource
from .folders import AsyncFoldersResource, FoldersResource
from .kubernetes import AsyncKubernetesResource, KubernetesResource
from .lookup_tables import AsyncLookupTablesResource, LookupTablesResource
from .me import AsyncMeResource, MeResource
from .notes import AsyncNotesResource, NotesResource
from .notification_channels import (
    AsyncNotificationChannelsResource,
    NotificationChannelsResource,
)
from .plan import AsyncPlanResource, PlanResource
from .providers import AsyncProvidersResource, ProvidersResource
from .report_schedules import AsyncReportSchedulesResource, ReportSchedulesResource
from .saved_filters import AsyncSavedFiltersResource, SavedFiltersResource
from .savings_decline_rules import (
    AsyncSavingsDeclineRulesResource,
    SavingsDeclineRulesResource,
)
from .savings_findings import AsyncSavingsFindingsResource, SavingsFindingsResource
from .savings_views import AsyncSavingsViewsResource, SavingsViewsResource
from .segments import AsyncSegmentsResource, SegmentsResource
from .tag_keys import AsyncTagKeysResource, TagKeysResource
from .teams import AsyncTeamsResource, TeamsResource
from .usage import AsyncUsageResource, UsageResource
from .users import AsyncUsersResource, UsersResource
from .virtual_tags import AsyncVirtualTagsResource, VirtualTagsResource
from .workspace_connections import (
    AsyncWorkspaceConnectionsResource,
    WorkspaceConnectionsResource,
)
from .workspaces import AsyncWorkspacesResource, WorkspacesResource


class Resources:
    def __init__(self, client: SyncBase) -> None:
        self.ai_usage = AiUsageResource(client)
        self.allocation = AllocationResource(client)
        self.allocation_rules = AllocationRulesResource(client)
        self.anomalies = AnomaliesResource(client)
        self.audit_logs = AuditLogsResource(client)
        self.bigquery = BigqueryResource(client)
        self.billed_resources = BilledResourcesResource(client)
        self.budgets = BudgetsResource(client)
        self.business_metrics = BusinessMetricsResource(client)
        self.calculations = CalculationsResource(client)
        self.change_events = ChangeEventsResource(client)
        self.commitments = CommitmentsResource(client)
        self.connections = ConnectionsResource(client)
        self.cost_adjustments = CostAdjustmentsResource(client)
        self.cost_alerts = CostAlertsResource(client)
        self.cost_estimates = CostEstimatesResource(client)
        self.cost_filters = CostFiltersResource(client)
        self.cost_reports = CostReportsResource(client)
        self.costs = CostsResource(client)
        self.currencies = CurrenciesResource(client)
        self.dashboards = DashboardsResource(client)
        self.data_processing_agreement = DataProcessingAgreementResource(client)
        self.events = EventsResource(client)
        self.exchange_rates = ExchangeRatesResource(client)
        self.folders = FoldersResource(client)
        self.kubernetes = KubernetesResource(client)
        self.lookup_tables = LookupTablesResource(client)
        self.me = MeResource(client)
        self.notes = NotesResource(client)
        self.notification_channels = NotificationChannelsResource(client)
        self.plan = PlanResource(client)
        self.providers = ProvidersResource(client)
        self.report_schedules = ReportSchedulesResource(client)
        self.saved_filters = SavedFiltersResource(client)
        self.savings_decline_rules = SavingsDeclineRulesResource(client)
        self.savings_findings = SavingsFindingsResource(client)
        self.savings_views = SavingsViewsResource(client)
        self.segments = SegmentsResource(client)
        self.tag_keys = TagKeysResource(client)
        self.teams = TeamsResource(client)
        self.usage = UsageResource(client)
        self.users = UsersResource(client)
        self.virtual_tags = VirtualTagsResource(client)
        self.workspace_connections = WorkspaceConnectionsResource(client)
        self.workspaces = WorkspacesResource(client)


class AsyncResources:
    def __init__(self, client: AsyncBase) -> None:
        self.ai_usage = AsyncAiUsageResource(client)
        self.allocation = AsyncAllocationResource(client)
        self.allocation_rules = AsyncAllocationRulesResource(client)
        self.anomalies = AsyncAnomaliesResource(client)
        self.audit_logs = AsyncAuditLogsResource(client)
        self.bigquery = AsyncBigqueryResource(client)
        self.billed_resources = AsyncBilledResourcesResource(client)
        self.budgets = AsyncBudgetsResource(client)
        self.business_metrics = AsyncBusinessMetricsResource(client)
        self.calculations = AsyncCalculationsResource(client)
        self.change_events = AsyncChangeEventsResource(client)
        self.commitments = AsyncCommitmentsResource(client)
        self.connections = AsyncConnectionsResource(client)
        self.cost_adjustments = AsyncCostAdjustmentsResource(client)
        self.cost_alerts = AsyncCostAlertsResource(client)
        self.cost_estimates = AsyncCostEstimatesResource(client)
        self.cost_filters = AsyncCostFiltersResource(client)
        self.cost_reports = AsyncCostReportsResource(client)
        self.costs = AsyncCostsResource(client)
        self.currencies = AsyncCurrenciesResource(client)
        self.dashboards = AsyncDashboardsResource(client)
        self.data_processing_agreement = AsyncDataProcessingAgreementResource(client)
        self.events = AsyncEventsResource(client)
        self.exchange_rates = AsyncExchangeRatesResource(client)
        self.folders = AsyncFoldersResource(client)
        self.kubernetes = AsyncKubernetesResource(client)
        self.lookup_tables = AsyncLookupTablesResource(client)
        self.me = AsyncMeResource(client)
        self.notes = AsyncNotesResource(client)
        self.notification_channels = AsyncNotificationChannelsResource(client)
        self.plan = AsyncPlanResource(client)
        self.providers = AsyncProvidersResource(client)
        self.report_schedules = AsyncReportSchedulesResource(client)
        self.saved_filters = AsyncSavedFiltersResource(client)
        self.savings_decline_rules = AsyncSavingsDeclineRulesResource(client)
        self.savings_findings = AsyncSavingsFindingsResource(client)
        self.savings_views = AsyncSavingsViewsResource(client)
        self.segments = AsyncSegmentsResource(client)
        self.tag_keys = AsyncTagKeysResource(client)
        self.teams = AsyncTeamsResource(client)
        self.usage = AsyncUsageResource(client)
        self.users = AsyncUsersResource(client)
        self.virtual_tags = AsyncVirtualTagsResource(client)
        self.workspace_connections = AsyncWorkspaceConnectionsResource(client)
        self.workspaces = AsyncWorkspacesResource(client)
