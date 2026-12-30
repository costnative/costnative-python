"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import decimal
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.create_workspace_request import CreateWorkspaceRequest
from ..models.exchange_rate_policy_status import ExchangeRatePolicyStatus
from ..models.idle_capacity_spread import IdleCapacitySpread
from ..models.set_tag_policy_request import SetTagPolicyRequest
from ..models.tag_policy import TagPolicy
from ..models.tag_policy_rule_request import TagPolicyRuleRequest
from ..models.update_workspace_report_defaults_request import (
    UpdateWorkspaceReportDefaultsRequest,
)
from ..models.update_workspace_request import UpdateWorkspaceRequest
from ..models.workspace import Workspace
from ..models.workspace_conversion_method import WorkspaceConversionMethod
from ..models.workspace_page import WorkspacePage
from ..models.workspace_report_defaults_request import WorkspaceReportDefaultsRequest
from ..types import UNSET, Unset

_CREATE: Operation[Workspace] = Operation(
    "workspaces.create",
    "POST",
    "/v1/workspaces",
    {201: Workspace.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "workspaces.delete", "DELETE", "/v1/workspaces/{workspaceId}", {}
)
_GET: Operation[Workspace] = Operation(
    "workspaces.get",
    "GET",
    "/v1/workspaces/{workspaceId}",
    {200: Workspace.from_dict},
    versioned=True,
)
_GET_EXCHANGE_RATE_POLICY: Operation[ExchangeRatePolicyStatus] = Operation(
    "workspaces.get_exchange_rate_policy",
    "GET",
    "/v1/workspaces/{workspaceId}/exchange-rate-policy",
    {200: ExchangeRatePolicyStatus.from_dict},
)
_GET_TAG_POLICY: Operation[TagPolicy] = Operation(
    "workspaces.get_tag_policy",
    "GET",
    "/v1/workspaces/{workspaceId}/tag-policy",
    {200: TagPolicy.from_dict},
)
_LIST: Operation[WorkspacePage] = Operation(
    "workspaces.list",
    "GET",
    "/v1/workspaces",
    {200: WorkspacePage.from_dict},
    largest_page=100,
)
_SET_TAG_POLICY: Operation[TagPolicy] = Operation(
    "workspaces.set_tag_policy",
    "PUT",
    "/v1/workspaces/{workspaceId}/tag-policy",
    {200: TagPolicy.from_dict},
)
_UPDATE: Operation[Workspace] = Operation(
    "workspaces.update",
    "PATCH",
    "/v1/workspaces/{workspaceId}",
    {200: Workspace.from_dict},
    versioned=True,
)


class WorkspacesResource(Resource):
    """The operations of ``client.workspaces``."""

    def create(
        self,
        *,
        name: str,
        currency: str,
        time_zone: str | Unset = UNSET,
        is_currency_conversion_enabled: bool | Unset = UNSET,
        conversion_method: WorkspaceConversionMethod | Unset = UNSET,
        is_collection_enabled: bool | Unset = UNSET,
        spread_commitment_discounts: bool | Unset = UNSET,
        idle_capacity_spread: IdleCapacitySpread | str | Unset = UNSET,
        report_defaults: WorkspaceReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        anomalies_exclude_marketplace: bool | Unset = UNSET,
        anomalies_exclude_commitment_fees: bool | Unset = UNSET,
        anomaly_notification_threshold: decimal.Decimal | str | Unset = UNSET,
        is_anomaly_notification_enabled: bool | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        commitment_expiry_notice_days: int | Unset = UNSET,
        commitment_expiry_channel_ids: builtins.list[str] | Unset = UNSET,
        record_day: int | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Create workspace.

        Creates a new workspace for organizing cost data. Needs an organization token with `createWorkspace`.

        It sends `POST /v1/workspaces`.

        Args:
            name: The workspace's name, which no other workspace of the organization has. At most 200
                characters.
            currency: The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is
                converted into while conversion is on, and what a figure is shown in where none is billed
                while it is off. One of `EUR`, `USD`, `GBP`, `JPY`, `AUD`, `CAD`, `CHF`, `CNY`, `INR` and
                `BRL`.
            time_zone: The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its
                "today", its budget and alert periods and the default of its report schedules. Left out, it is
                `UTC`.
            is_currency_conversion_enabled: Whether every figure is converted into the workspace's `currency`.
                Off, figures keep their billing currency. Left out, it is `true`.
            conversion_method: Which exchange rate converts a charge: `monthlyAverage`, the ECB average over
                the charge's month, or `transactionDate`, the ECB rate on the charge's day. Left out, it is
                `monthlyAverage`.
            is_collection_enabled: Whether Costnative collects from the workspace's connections on its own
                schedule. Off, a connection is still collected on request, and on schedule while another
                workspace syncs it. Left out, it is `true`.
            spread_commitment_discounts: Whether the workspace's effective cost figures spread AWS Savings
                Plan and Reserved Instance discounts evenly across each day's eligible usage. Billed figures,
                connection totals and commitment coverage stay the same. Left out, it is `false`.
            idle_capacity_spread: How the workspace's figures show a Kubernetes cluster's idle capacity: `off`
                as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster
                or the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency
                figures stay the same. Left out, it is `off`.
            report_defaults: What a new cost report in the workspace starts from, the workspace's first report
                included. A part left out is what a new workspace starts with.
            anomalies_exclude_marketplace: Whether anomaly detection leaves out marketplace charges. Left out,
                it is `true`.
            anomalies_exclude_commitment_fees: Whether anomaly detection leaves out commitment fees:
                reservation and Savings Plan purchases and their recurring fees. Left out, it is `true`.
            anomaly_notification_threshold: The smallest rise over the usual cost that notifies of an anomaly,
                for a lasting increase what it adds a month, in the currency the workspace shows its figures
                in. Left out, it is `0`, which notifies of every anomaly. 0 or more, below 10^20 and with at
                most 8 decimal places.
            is_anomaly_notification_enabled: Whether anyone is notified of the workspace's anomalies. Off,
                they are still found and listed. Left out, it is `true`.
            anomaly_channel_ids: The notification channels that hear of the workspace's anomalies. Left out,
                they are notified in Costnative alone. At most 20.
            commitment_expiry_notice_days: How many days before its end a commitment counts as expiring and
                the workspace is notified. Left out, it is `30`. From 7 to 180.
            commitment_expiry_channel_ids: The notification channels that hear of the workspace's expiring
                commitments. Left out, they are notified in Costnative alone. At most 20.
            record_day: The day of the month, in the workspace's calendar, on which each saved cost report
                keeps a copy of the month before. The live figures go on following the providers' corrections.
                Left out, it is `16`. From 1 to 28.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateWorkspaceRequest(
                name=name,
                currency=currency,
                time_zone=time_zone,
                is_currency_conversion_enabled=is_currency_conversion_enabled,
                conversion_method=conversion_method,
                is_collection_enabled=is_collection_enabled,
                spread_commitment_discounts=spread_commitment_discounts,
                idle_capacity_spread=idle_capacity_spread,
                report_defaults=report_defaults,
                anomalies_exclude_marketplace=anomalies_exclude_marketplace,
                anomalies_exclude_commitment_fees=anomalies_exclude_commitment_fees,
                anomaly_notification_threshold=anomaly_notification_threshold,
                is_anomaly_notification_enabled=is_anomaly_notification_enabled,
                anomaly_channel_ids=anomaly_channel_ids,
                commitment_expiry_notice_days=commitment_expiry_notice_days,
                commitment_expiry_channel_ids=commitment_expiry_channel_ids,
                record_day=record_day,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        workspace_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete workspace.

        Deletes a workspace; its reports, dashboards, budgets and everything else in it go with it and cannot
        be restored. The connections it used belong to the organization and keep their cost data. Needs an
        organization token with `deleteWorkspace`.

        It sends `DELETE /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(workspace_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Get workspace.

        Returns details of a specific workspace. Needs a token with `viewWorkspace` on the workspace.

        It sends `GET /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(workspace_id,), timeout=timeout, response_info=response_info
        )

    def get_exchange_rate_policy(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ExchangeRatePolicyStatus:
        """Get the workspace's exchange rate policy.

        The conversion method, the named rate source, and the period the policy applies to. Read-only: the
        policy is an accounting decision recorded with the account, not a setting. Needs a token with
        `viewCosts` on the workspace.

        It sends `GET /v1/workspaces/{workspaceId}/exchange-rate-policy`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_EXCHANGE_RATE_POLICY,
            ids=(workspace_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_tag_policy(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagPolicy:
        """Get the workspace's tag policy.

        The tag keys every cost row must carry, per provider and account, with the values a key takes where
        the policy lists them, in the order written, and the cost report that lists non-compliant cost by
        account. A workspace that never saved a policy answers no rules. Needs a token with `viewTags` on the
        workspace.

        It sends `GET /v1/workspaces/{workspaceId}/tag-policy`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_TAG_POLICY,
            ids=(workspace_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Workspace, WorkspacePage]:
        """List workspaces.

        Returns all workspaces for the authenticated organization, by name. Needs a token with
        `viewWorkspace`; a workspace token lists its own workspace only.

        It sends `GET /v1/workspaces`.

        Args:
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST, {"search": search, "page": page, "limit": limit}, (), timeout
            ),
        )

    def set_tag_policy(
        self,
        workspace_id: str,
        *,
        rules: Sequence[TagPolicyRuleRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagPolicy:
        """Set tag policy.

        Replaces the policy whole with the rules sent, in order, and returns it as stored. An empty rule list
        clears it, and every cost row then reads as compliant. Saving the first rules also creates the cost
        report that lists non-compliant cost by account, named by costReportId. A required key sent without
        allowedTagValues takes any value, so a client that does not know the field clears them. Costnative
        measures the policy and changes nothing in the cloud. Needs a token with `manageTags` on the
        workspace.

        It sends `PUT /v1/workspaces/{workspaceId}/tag-policy`.

        Args:
            workspace_id: The workspace's ID.
            rules: The policy's rules, in place of the ones it has. Cost must meet every rule that applies to
                it. An empty list removes them all. At most 20, whose keys, allowed values and account IDs
                take up at most 32 KiB together.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_TAG_POLICY,
            ids=(workspace_id,),
            json=SetTagPolicyRequest(rules=as_list(rules)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        workspace_id: str,
        *,
        name: str | Unset = UNSET,
        currency: str | Unset = UNSET,
        is_currency_conversion_enabled: bool | Unset = UNSET,
        conversion_method: WorkspaceConversionMethod | Unset = UNSET,
        is_collection_enabled: bool | Unset = UNSET,
        spread_commitment_discounts: bool | Unset = UNSET,
        idle_capacity_spread: IdleCapacitySpread | str | Unset = UNSET,
        time_zone: str | Unset = UNSET,
        report_defaults: UpdateWorkspaceReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        default_dashboard_id: None | str | Unset = UNSET,
        anomalies_exclude_marketplace: bool | Unset = UNSET,
        anomalies_exclude_commitment_fees: bool | Unset = UNSET,
        anomaly_notification_threshold: decimal.Decimal | str | Unset = UNSET,
        is_anomaly_notification_enabled: bool | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        commitment_expiry_notice_days: int | Unset = UNSET,
        commitment_expiry_channel_ids: builtins.list[str] | Unset = UNSET,
        record_day: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Update workspace.

        Changes the settings the body names. A field left out keeps its value, down to one part of
        reportDefaults, and null is refused but for defaultDashboardId and reportDefaults.savedFilterId, which
        it empties. An empty channel list removes its channels. The currency changes in place, whether
        conversion is on or off. Needs an organization token with `updateWorkspace` to change the workspace,
        `updateDashboard` too to change its default dashboard, and `updateSavedFilter` too to change the saved
        filter its new reports open with.

        It sends `PATCH /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            name: The workspace's name, which no other workspace of the organization has. Left out, it stays
                as it is. At most 200 characters.
            currency: The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is
                converted into while conversion is on, and what a figure is shown in where none is billed
                while it is off. One of `EUR`, `USD`, `GBP`, `JPY`, `AUD`, `CAD`, `CHF`, `CNY`, `INR` and
                `BRL`. A change restates past figures too. Left out, it stays as it is.
            is_currency_conversion_enabled: Whether every figure is converted into the workspace's `currency`.
                Off, figures keep their billing currency. Left out, it stays as it is.
            conversion_method: Which exchange rate converts a charge: `monthlyAverage`, the ECB average over
                the charge's month, or `transactionDate`, the ECB rate on the charge's day. Left out, it stays
                as it is.
            is_collection_enabled: Whether Costnative collects from the workspace's connections on its own
                schedule. Off, a connection is still collected on request, and on schedule while another
                workspace syncs it. Left out, it stays as it is.
            spread_commitment_discounts: Whether the workspace's effective cost figures spread AWS Savings
                Plan and Reserved Instance discounts evenly across each day's eligible usage. Billed figures,
                connection totals and commitment coverage stay the same. Left out, it stays as it is.
            idle_capacity_spread: How the workspace's figures show a Kubernetes cluster's idle capacity: `off`
                as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster
                or the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency
                figures stay the same. Left out, it stays as it is.
            time_zone: The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its
                "today", its budget and alert periods and the default of its report schedules. Left out, it
                stays as it is.
            report_defaults: What a new cost report in the workspace starts from. A part left out stays as it
                is.
            default_dashboard_id: The workspace's default dashboard, which Costnative marks and lists ahead of
                the others. The one a team's members open after signing in is their team's own, on its
                workspace access. Null leaves the workspace without one, but one the token may not see stays.
                Left out, it stays as it is.
            anomalies_exclude_marketplace: Whether anomaly detection leaves out marketplace charges. Left out,
                it stays as it is.
            anomalies_exclude_commitment_fees: Whether anomaly detection leaves out commitment fees:
                reservation and Savings Plan purchases and their recurring fees. Left out, it stays as it is.
            anomaly_notification_threshold: The smallest rise over the usual cost that notifies of an anomaly,
                for a lasting increase what it adds a month, in the currency the workspace shows its figures
                in. `0` notifies of every anomaly. 0 or more, below 10^20 and with at most 8 decimal places.
                Left out, it stays as it is.
            is_anomaly_notification_enabled: Whether anyone is notified of the workspace's anomalies. Off,
                they are still found and listed. Left out, it stays as it is.
            anomaly_channel_ids: The notification channels that hear of the workspace's anomalies. An empty
                list removes them all, which leaves the notifications in Costnative. Left out, they stay as
                they are. At most 20.
            commitment_expiry_notice_days: How many days before its end a commitment counts as expiring and
                the workspace is notified. Left out, it stays as it is. From 7 to 180.
            commitment_expiry_channel_ids: The notification channels that hear of the workspace's expiring
                commitments. An empty list removes them all, which leaves the notifications in Costnative.
                Left out, they stay as they are. At most 20.
            record_day: The day of the month, in the workspace's calendar, on which each saved cost report
                keeps a copy of the month before. The live figures go on following the providers' corrections.
                Left out, it stays as it is. From 1 to 28.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(workspace_id,),
            json=UpdateWorkspaceRequest(
                name=name,
                currency=currency,
                is_currency_conversion_enabled=is_currency_conversion_enabled,
                conversion_method=conversion_method,
                is_collection_enabled=is_collection_enabled,
                spread_commitment_discounts=spread_commitment_discounts,
                idle_capacity_spread=idle_capacity_spread,
                time_zone=time_zone,
                report_defaults=report_defaults,
                default_dashboard_id=default_dashboard_id,
                anomalies_exclude_marketplace=anomalies_exclude_marketplace,
                anomalies_exclude_commitment_fees=anomalies_exclude_commitment_fees,
                anomaly_notification_threshold=anomaly_notification_threshold,
                is_anomaly_notification_enabled=is_anomaly_notification_enabled,
                anomaly_channel_ids=anomaly_channel_ids,
                commitment_expiry_notice_days=commitment_expiry_notice_days,
                commitment_expiry_channel_ids=commitment_expiry_channel_ids,
                record_day=record_day,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncWorkspacesResource(AsyncResource):
    """The operations of ``client.workspaces``."""

    async def create(
        self,
        *,
        name: str,
        currency: str,
        time_zone: str | Unset = UNSET,
        is_currency_conversion_enabled: bool | Unset = UNSET,
        conversion_method: WorkspaceConversionMethod | Unset = UNSET,
        is_collection_enabled: bool | Unset = UNSET,
        spread_commitment_discounts: bool | Unset = UNSET,
        idle_capacity_spread: IdleCapacitySpread | str | Unset = UNSET,
        report_defaults: WorkspaceReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        anomalies_exclude_marketplace: bool | Unset = UNSET,
        anomalies_exclude_commitment_fees: bool | Unset = UNSET,
        anomaly_notification_threshold: decimal.Decimal | str | Unset = UNSET,
        is_anomaly_notification_enabled: bool | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        commitment_expiry_notice_days: int | Unset = UNSET,
        commitment_expiry_channel_ids: builtins.list[str] | Unset = UNSET,
        record_day: int | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Create workspace.

        Creates a new workspace for organizing cost data. Needs an organization token with `createWorkspace`.

        It sends `POST /v1/workspaces`.

        Args:
            name: The workspace's name, which no other workspace of the organization has. At most 200
                characters.
            currency: The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is
                converted into while conversion is on, and what a figure is shown in where none is billed
                while it is off. One of `EUR`, `USD`, `GBP`, `JPY`, `AUD`, `CAD`, `CHF`, `CNY`, `INR` and
                `BRL`.
            time_zone: The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its
                "today", its budget and alert periods and the default of its report schedules. Left out, it is
                `UTC`.
            is_currency_conversion_enabled: Whether every figure is converted into the workspace's `currency`.
                Off, figures keep their billing currency. Left out, it is `true`.
            conversion_method: Which exchange rate converts a charge: `monthlyAverage`, the ECB average over
                the charge's month, or `transactionDate`, the ECB rate on the charge's day. Left out, it is
                `monthlyAverage`.
            is_collection_enabled: Whether Costnative collects from the workspace's connections on its own
                schedule. Off, a connection is still collected on request, and on schedule while another
                workspace syncs it. Left out, it is `true`.
            spread_commitment_discounts: Whether the workspace's effective cost figures spread AWS Savings
                Plan and Reserved Instance discounts evenly across each day's eligible usage. Billed figures,
                connection totals and commitment coverage stay the same. Left out, it is `false`.
            idle_capacity_spread: How the workspace's figures show a Kubernetes cluster's idle capacity: `off`
                as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster
                or the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency
                figures stay the same. Left out, it is `off`.
            report_defaults: What a new cost report in the workspace starts from, the workspace's first report
                included. A part left out is what a new workspace starts with.
            anomalies_exclude_marketplace: Whether anomaly detection leaves out marketplace charges. Left out,
                it is `true`.
            anomalies_exclude_commitment_fees: Whether anomaly detection leaves out commitment fees:
                reservation and Savings Plan purchases and their recurring fees. Left out, it is `true`.
            anomaly_notification_threshold: The smallest rise over the usual cost that notifies of an anomaly,
                for a lasting increase what it adds a month, in the currency the workspace shows its figures
                in. Left out, it is `0`, which notifies of every anomaly. 0 or more, below 10^20 and with at
                most 8 decimal places.
            is_anomaly_notification_enabled: Whether anyone is notified of the workspace's anomalies. Off,
                they are still found and listed. Left out, it is `true`.
            anomaly_channel_ids: The notification channels that hear of the workspace's anomalies. Left out,
                they are notified in Costnative alone. At most 20.
            commitment_expiry_notice_days: How many days before its end a commitment counts as expiring and
                the workspace is notified. Left out, it is `30`. From 7 to 180.
            commitment_expiry_channel_ids: The notification channels that hear of the workspace's expiring
                commitments. Left out, they are notified in Costnative alone. At most 20.
            record_day: The day of the month, in the workspace's calendar, on which each saved cost report
                keeps a copy of the month before. The live figures go on following the providers' corrections.
                Left out, it is `16`. From 1 to 28.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateWorkspaceRequest(
                name=name,
                currency=currency,
                time_zone=time_zone,
                is_currency_conversion_enabled=is_currency_conversion_enabled,
                conversion_method=conversion_method,
                is_collection_enabled=is_collection_enabled,
                spread_commitment_discounts=spread_commitment_discounts,
                idle_capacity_spread=idle_capacity_spread,
                report_defaults=report_defaults,
                anomalies_exclude_marketplace=anomalies_exclude_marketplace,
                anomalies_exclude_commitment_fees=anomalies_exclude_commitment_fees,
                anomaly_notification_threshold=anomaly_notification_threshold,
                is_anomaly_notification_enabled=is_anomaly_notification_enabled,
                anomaly_channel_ids=anomaly_channel_ids,
                commitment_expiry_notice_days=commitment_expiry_notice_days,
                commitment_expiry_channel_ids=commitment_expiry_channel_ids,
                record_day=record_day,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        workspace_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete workspace.

        Deletes a workspace; its reports, dashboards, budgets and everything else in it go with it and cannot
        be restored. The connections it used belong to the organization and keep their cost data. Needs an
        organization token with `deleteWorkspace`.

        It sends `DELETE /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(workspace_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Get workspace.

        Returns details of a specific workspace. Needs a token with `viewWorkspace` on the workspace.

        It sends `GET /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(workspace_id,), timeout=timeout, response_info=response_info
        )

    async def get_exchange_rate_policy(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ExchangeRatePolicyStatus:
        """Get the workspace's exchange rate policy.

        The conversion method, the named rate source, and the period the policy applies to. Read-only: the
        policy is an accounting decision recorded with the account, not a setting. Needs a token with
        `viewCosts` on the workspace.

        It sends `GET /v1/workspaces/{workspaceId}/exchange-rate-policy`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_EXCHANGE_RATE_POLICY,
            ids=(workspace_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_tag_policy(
        self,
        workspace_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagPolicy:
        """Get the workspace's tag policy.

        The tag keys every cost row must carry, per provider and account, with the values a key takes where
        the policy lists them, in the order written, and the cost report that lists non-compliant cost by
        account. A workspace that never saved a policy answers no rules. Needs a token with `viewTags` on the
        workspace.

        It sends `GET /v1/workspaces/{workspaceId}/tag-policy`.

        Args:
            workspace_id: The workspace's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_TAG_POLICY,
            ids=(workspace_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Workspace, WorkspacePage]:
        """List workspaces.

        Returns all workspaces for the authenticated organization, by name. Needs a token with
        `viewWorkspace`; a workspace token lists its own workspace only.

        It sends `GET /v1/workspaces`.

        Args:
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST, {"search": search, "page": page, "limit": limit}, (), timeout
            ),
        )

    async def set_tag_policy(
        self,
        workspace_id: str,
        *,
        rules: Sequence[TagPolicyRuleRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> TagPolicy:
        """Set tag policy.

        Replaces the policy whole with the rules sent, in order, and returns it as stored. An empty rule list
        clears it, and every cost row then reads as compliant. Saving the first rules also creates the cost
        report that lists non-compliant cost by account, named by costReportId. A required key sent without
        allowedTagValues takes any value, so a client that does not know the field clears them. Costnative
        measures the policy and changes nothing in the cloud. Needs a token with `manageTags` on the
        workspace.

        It sends `PUT /v1/workspaces/{workspaceId}/tag-policy`.

        Args:
            workspace_id: The workspace's ID.
            rules: The policy's rules, in place of the ones it has. Cost must meet every rule that applies to
                it. An empty list removes them all. At most 20, whose keys, allowed values and account IDs
                take up at most 32 KiB together.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_TAG_POLICY,
            ids=(workspace_id,),
            json=SetTagPolicyRequest(rules=as_list(rules)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        workspace_id: str,
        *,
        name: str | Unset = UNSET,
        currency: str | Unset = UNSET,
        is_currency_conversion_enabled: bool | Unset = UNSET,
        conversion_method: WorkspaceConversionMethod | Unset = UNSET,
        is_collection_enabled: bool | Unset = UNSET,
        spread_commitment_discounts: bool | Unset = UNSET,
        idle_capacity_spread: IdleCapacitySpread | str | Unset = UNSET,
        time_zone: str | Unset = UNSET,
        report_defaults: UpdateWorkspaceReportDefaultsRequest
        | Mapping[str, Any]
        | Unset = UNSET,
        default_dashboard_id: None | str | Unset = UNSET,
        anomalies_exclude_marketplace: bool | Unset = UNSET,
        anomalies_exclude_commitment_fees: bool | Unset = UNSET,
        anomaly_notification_threshold: decimal.Decimal | str | Unset = UNSET,
        is_anomaly_notification_enabled: bool | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        commitment_expiry_notice_days: int | Unset = UNSET,
        commitment_expiry_channel_ids: builtins.list[str] | Unset = UNSET,
        record_day: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Workspace:
        """Update workspace.

        Changes the settings the body names. A field left out keeps its value, down to one part of
        reportDefaults, and null is refused but for defaultDashboardId and reportDefaults.savedFilterId, which
        it empties. An empty channel list removes its channels. The currency changes in place, whether
        conversion is on or off. Needs an organization token with `updateWorkspace` to change the workspace,
        `updateDashboard` too to change its default dashboard, and `updateSavedFilter` too to change the saved
        filter its new reports open with.

        It sends `PATCH /v1/workspaces/{workspaceId}`.

        Args:
            workspace_id: The workspace's ID.
            name: The workspace's name, which no other workspace of the organization has. Left out, it stays
                as it is. At most 200 characters.
            currency: The workspace's currency, as an ISO 4217 code such as `EUR`: what every figure is
                converted into while conversion is on, and what a figure is shown in where none is billed
                while it is off. One of `EUR`, `USD`, `GBP`, `JPY`, `AUD`, `CAD`, `CHF`, `CNY`, `INR` and
                `BRL`. A change restates past figures too. Left out, it stays as it is.
            is_currency_conversion_enabled: Whether every figure is converted into the workspace's `currency`.
                Off, figures keep their billing currency. Left out, it stays as it is.
            conversion_method: Which exchange rate converts a charge: `monthlyAverage`, the ECB average over
                the charge's month, or `transactionDate`, the ECB rate on the charge's day. Left out, it stays
                as it is.
            is_collection_enabled: Whether Costnative collects from the workspace's connections on its own
                schedule. Off, a connection is still collected on request, and on schedule while another
                workspace syncs it. Left out, it stays as it is.
            spread_commitment_discounts: Whether the workspace's effective cost figures spread AWS Savings
                Plan and Reserved Instance discounts evenly across each day's eligible usage. Billed figures,
                connection totals and commitment coverage stay the same. Left out, it stays as it is.
            idle_capacity_spread: How the workspace's figures show a Kubernetes cluster's idle capacity: `off`
                as a line of its own, `byCluster` and `byNode` shared each day among what ran on the cluster
                or the node, in proportion to its cost. A cluster's total and the Kubernetes efficiency
                figures stay the same. Left out, it stays as it is.
            time_zone: The IANA time zone the workspace's calendar follows, such as `Europe/Berlin`: its
                "today", its budget and alert periods and the default of its report schedules. Left out, it
                stays as it is.
            report_defaults: What a new cost report in the workspace starts from. A part left out stays as it
                is.
            default_dashboard_id: The workspace's default dashboard, which Costnative marks and lists ahead of
                the others. The one a team's members open after signing in is their team's own, on its
                workspace access. Null leaves the workspace without one, but one the token may not see stays.
                Left out, it stays as it is.
            anomalies_exclude_marketplace: Whether anomaly detection leaves out marketplace charges. Left out,
                it stays as it is.
            anomalies_exclude_commitment_fees: Whether anomaly detection leaves out commitment fees:
                reservation and Savings Plan purchases and their recurring fees. Left out, it stays as it is.
            anomaly_notification_threshold: The smallest rise over the usual cost that notifies of an anomaly,
                for a lasting increase what it adds a month, in the currency the workspace shows its figures
                in. `0` notifies of every anomaly. 0 or more, below 10^20 and with at most 8 decimal places.
                Left out, it stays as it is.
            is_anomaly_notification_enabled: Whether anyone is notified of the workspace's anomalies. Off,
                they are still found and listed. Left out, it stays as it is.
            anomaly_channel_ids: The notification channels that hear of the workspace's anomalies. An empty
                list removes them all, which leaves the notifications in Costnative. Left out, they stay as
                they are. At most 20.
            commitment_expiry_notice_days: How many days before its end a commitment counts as expiring and
                the workspace is notified. Left out, it stays as it is. From 7 to 180.
            commitment_expiry_channel_ids: The notification channels that hear of the workspace's expiring
                commitments. An empty list removes them all, which leaves the notifications in Costnative.
                Left out, they stay as they are. At most 20.
            record_day: The day of the month, in the workspace's calendar, on which each saved cost report
                keeps a copy of the month before. The live figures go on following the providers' corrections.
                Left out, it stays as it is. From 1 to 28.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(workspace_id,),
            json=UpdateWorkspaceRequest(
                name=name,
                currency=currency,
                is_currency_conversion_enabled=is_currency_conversion_enabled,
                conversion_method=conversion_method,
                is_collection_enabled=is_collection_enabled,
                spread_commitment_discounts=spread_commitment_discounts,
                idle_capacity_spread=idle_capacity_spread,
                time_zone=time_zone,
                report_defaults=report_defaults,
                default_dashboard_id=default_dashboard_id,
                anomalies_exclude_marketplace=anomalies_exclude_marketplace,
                anomalies_exclude_commitment_fees=anomalies_exclude_commitment_fees,
                anomaly_notification_threshold=anomaly_notification_threshold,
                is_anomaly_notification_enabled=is_anomaly_notification_enabled,
                anomaly_channel_ids=anomaly_channel_ids,
                commitment_expiry_notice_days=commitment_expiry_notice_days,
                commitment_expiry_channel_ids=commitment_expiry_channel_ids,
                record_day=record_day,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
