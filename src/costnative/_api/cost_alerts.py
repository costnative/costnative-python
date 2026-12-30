"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
import decimal
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.bulk_update_cost_alerts_request import BulkUpdateCostAlertsRequest
from ..models.cost_alert import CostAlert
from ..models.cost_alert_condition_request import CostAlertConditionRequest
from ..models.cost_alert_firing import CostAlertFiring
from ..models.cost_alert_firing_marked_expected import CostAlertFiringMarkedExpected
from ..models.cost_alert_firing_page import CostAlertFiringPage
from ..models.cost_alert_message_block_request import CostAlertMessageBlockRequest
from ..models.cost_alert_page import CostAlertPage
from ..models.cost_alert_preview import CostAlertPreview
from ..models.cost_alert_severity import CostAlertSeverity
from ..models.cost_alert_threshold_request import CostAlertThresholdRequest
from ..models.cost_alert_type import CostAlertType
from ..models.cost_alert_unit_cost_request import CostAlertUnitCostRequest
from ..models.cost_alerts_bulk_updated import CostAlertsBulkUpdated
from ..models.cost_basis import CostBasis
from ..models.create_cost_alert_request import CreateCostAlertRequest
from ..models.mark_cost_alert_firing_expected_request import (
    MarkCostAlertFiringExpectedRequest,
)
from ..models.notification_channel_type import NotificationChannelType
from ..models.object_access import ObjectAccess
from ..models.object_grant_entry import ObjectGrantEntry
from ..models.preview_cost_alert_request import PreviewCostAlertRequest
from ..models.report_grouping_request import ReportGroupingRequest
from ..models.set_object_access_request import SetObjectAccessRequest
from ..models.update_cost_alert_condition_request import UpdateCostAlertConditionRequest
from ..models.update_cost_alert_request import UpdateCostAlertRequest
from ..models.update_cost_alert_unit_cost_request import UpdateCostAlertUnitCostRequest
from ..types import UNSET, Unset

_BULK_UPDATE: Operation[CostAlertsBulkUpdated] = Operation(
    "cost_alerts.bulk_update",
    "POST",
    "/v1/cost-alerts/bulk",
    {200: CostAlertsBulkUpdated.from_dict},
)
_CREATE: Operation[CostAlert] = Operation(
    "cost_alerts.create",
    "POST",
    "/v1/cost-alerts",
    {201: CostAlert.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "cost_alerts.delete", "DELETE", "/v1/cost-alerts/{costAlertId}", {}
)
_DUPLICATE: Operation[CostAlert] = Operation(
    "cost_alerts.duplicate",
    "POST",
    "/v1/cost-alerts/{costAlertId}/duplicate",
    {201: CostAlert.from_dict},
    idempotent=True,
    versioned=True,
)
_GET: Operation[CostAlert] = Operation(
    "cost_alerts.get",
    "GET",
    "/v1/cost-alerts/{costAlertId}",
    {200: CostAlert.from_dict},
    versioned=True,
)
_GET_ACCESS: Operation[ObjectAccess] = Operation(
    "cost_alerts.get_access",
    "GET",
    "/v1/cost-alerts/{costAlertId}/access",
    {200: ObjectAccess.from_dict},
)
_LIST: Operation[CostAlertPage] = Operation(
    "cost_alerts.list",
    "GET",
    "/v1/cost-alerts",
    {200: CostAlertPage.from_dict},
    largest_page=100,
)
_LIST_FIRINGS: Operation[CostAlertFiringPage] = Operation(
    "cost_alerts.list_firings",
    "GET",
    "/v1/cost-alerts/{costAlertId}/firings",
    {200: CostAlertFiringPage.from_dict},
    largest_page=100,
)
_MARK_FIRING_EXPECTED: Operation[CostAlertFiringMarkedExpected] = Operation(
    "cost_alerts.mark_firing_expected",
    "POST",
    "/v1/cost-alerts/{costAlertId}/firings/{costAlertFiringId}/mark-expected",
    {200: CostAlertFiringMarkedExpected.from_dict},
    versioned=True,
)
_PREVIEW: Operation[CostAlertPreview] = Operation(
    "cost_alerts.preview",
    "POST",
    "/v1/cost-alerts/preview",
    {200: CostAlertPreview.from_dict},
)
_SEND_TEST: Operation[None] = Operation(
    "cost_alerts.send_test", "POST", "/v1/cost-alerts/{costAlertId}/test", {}
)
_SET_ACCESS: Operation[ObjectAccess] = Operation(
    "cost_alerts.set_access",
    "PUT",
    "/v1/cost-alerts/{costAlertId}/access",
    {200: ObjectAccess.from_dict},
)
_UPDATE: Operation[CostAlert] = Operation(
    "cost_alerts.update",
    "PATCH",
    "/v1/cost-alerts/{costAlertId}",
    {200: CostAlert.from_dict},
    versioned=True,
)


class CostAlertsResource(Resource):
    """The operations of ``client.cost_alerts``."""

    def bulk_update(
        self,
        *,
        cost_alert_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertsBulkUpdated:
        """Bulk update cost alerts.

        Changes the fields the body names on up to 100 cost alerts of a workspace, all or none, each as an
        update of that alert alone changes it. It names at least one field. Needs a token with
        `manageCostAlerts` on the workspace.

        It sends `POST /v1/cost-alerts/bulk`.

        Args:
            cost_alert_ids: The cost alerts to change. When one of them is not found, none changes. From 1 to
                100.
            workspace_id: The workspace the cost alerts are in. Left out, it is the client's `workspace_id`.
            is_enabled: Whether the alerts are on. `false` pauses them until they are resumed, `true` resumes
                those that are paused. Left out, each stays as it is.
            is_archived: Whether the alerts are archived. An archived alert keeps its firings and is never
                checked. `false` brings the archived ones back and resumes them, unless `is_enabled` is
                `false` as well. Left out, each stays as it is.
            severity: How urgent the alerts are: `info`, `warning` or `critical`. Left out, each stays as it
                is.
            channel_ids: The notification channels every alert is sent to, in place of its current ones. An
                empty list removes them all. Left out, each keeps its own. At most 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _BULK_UPDATE,
            json=BulkUpdateCostAlertsRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                cost_alert_ids=cost_alert_ids,
                is_enabled=is_enabled,
                is_archived=is_archived,
                severity=severity,
                channel_ids=channel_ids,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def create(
        self,
        *,
        name: str,
        type_: CostAlertType | str,
        threshold: CostAlertThresholdRequest | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        channel_ids: builtins.list[str] | None | Unset = UNSET,
        evaluation_interval_minutes: int | Unset = UNSET,
        condition: CostAlertConditionRequest | Mapping[str, Any] | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        unit_cost: CostAlertUnitCostRequest | Mapping[str, Any] | None | Unset = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        notify_on_recovery: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        resumes_at: datetime.datetime | None | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Create cost alert.

        Creates a new cost alert and returns it as stored. Without viewCosts on the workspace the status reads
        withheld and notEvaluatedReason and updatedAt null. `type_` says what the alert watches. A `cost`
        alert measures what its `condition` says and takes `threshold.amount`, or `threshold.percent` where
        the condition compares. A condition on `grossMargin` takes `threshold.percent`, and where it compares
        also `threshold.percentagePoints`. One on `commitmentCoverage` takes `threshold.percent`. One on
        `usage` counts `condition.usageUnit`, and its `threshold.amount` is a quantity of that unit. A
        `tagCoverage` alert is set off once the workspace's tag coverage falls below `threshold.percent`. An
        `anomaly` alert scores each value of `group_by`, which it requires, on the last settled day against
        its own daily pattern as anomaly detection scores spend, and is set off once the cost is above the
        usual daily cost by at least `threshold.amount`, where 0 tells every value that stands out. Needs a
        token with `manageCostAlerts` on the workspace.

        It sends `POST /v1/cost-alerts`.

        Args:
            name: The cost alert's name. At most 255 characters.
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`. Which one the alert takes follows from `type_` and `condition`. Any other
                is refused.
            workspace_id: The workspace to create the cost alert in. Left out, it is the client's
                `workspace_id`.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Left out, every change counts.
            connection_ids: The connections whose cost counts. Left out or null, all of the workspace's do.
                From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            channel_ids: The notification channels it is sent to. Left out, there are none. At most 20.
            evaluation_interval_minutes: How many minutes lie between two checks of the alert. Left out, it is
                `60`. From 15 to 1440.
            condition: What a `cost` alert measures and when it is set off. Required for that kind, refused
                for the others.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. Left out or empty, one figure is checked. At most 1.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it is `warning`.
            unit_cost: What the cost is divided by. Required for a condition on `unitCost` or `grossMargin`,
                refused for every other alert.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it is `false`.
            notify_on_recovery: Whether the notification channels are also told when it is over, at most once
                a day for the alert or for each value of its grouping. Left out, it is `false`.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Left out, every cost counts.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to
                90.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out, it
                is `effective`.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. Left out, there are none. At most 3.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. Left out, there is none.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none.
                At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. They have to be able to see the workspace. Left out, it names nobody.
            is_enabled: Whether the alert is on. With `false` it starts paused and is not checked until it is
                resumed. Left out, it is `true`.
            resumes_at: When the pause ends, after now and at most 7 days ahead. The first check after it
                resumes the alert. Refused unless `is_enabled` is `false`. Left out, the pause lasts until the
                alert is resumed.
            is_archived: Whether the alert starts archived. An archived alert is never checked, and a list
                leaves it out unless asked for. Left out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateCostAlertRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                channel_ids=channel_ids,
                evaluation_interval_minutes=evaluation_interval_minutes,
                condition=condition,
                group_by=as_list(group_by),
                severity=severity,
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                notify_on_recovery=notify_on_recovery,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
                saved_filter_id=saved_filter_id,
                message_note=message_note,
                notify_user_id=notify_user_id,
                is_enabled=is_enabled,
                resumes_at=resumes_at,
                is_archived=is_archived,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        cost_alert_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost alert.

        Deletes a cost alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `DELETE /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(cost_alert_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def duplicate(
        self,
        cost_alert_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Duplicate cost alert.

        Creates a paused copy of a cost alert named "Copy of" it, with its threshold, scope, condition,
        grouping, severity and channels and none of its history, and returns the copy. Without viewCosts on
        the workspace its notEvaluatedReason and updatedAt read null. Needs a token with `manageCostAlerts` on
        the workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/duplicate`.

        Args:
            cost_alert_id: The cost alert's ID.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DUPLICATE,
            ids=(cost_alert_id,),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Get cost alert.

        Returns a specific cost alert. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(cost_alert_id,), timeout=timeout, response_info=response_info
        )

    def get_access(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get cost alert access.

        Returns whether the cost alert is restricted and who its grants name. A restricted cost alert is
        reached only by the members, teams or organization a grant names, at Can view, Can edit or Can manage,
        and by the organization's Owners and service tokens; workspace access still bounds every grant. Needs
        Can manage on the cost alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}/access`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_ACCESS,
            ids=(cost_alert_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        include_archived: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostAlert, CostAlertPage]:
        """List cost alerts.

        Returns the cost alerts of a workspace, newest first. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-alerts`.

        Args:
            workspace_id: The workspace whose cost alerts are listed. Left out, it is the client's
                `workspace_id`.
            include_archived: Lists archived alerts too; they are left out by default.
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
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "includeArchived": include_archived,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_firings(
        self,
        cost_alert_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CostAlertFiring, CostAlertFiringPage]:
        """List cost alert firings.

        Lists the times a cost alert was set off, newest first. Needs a token with `viewCosts` on the
        workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}/firings`.

        Args:
            cost_alert_id: The cost alert's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_FIRINGS, {"page": page, "limit": limit}, (cost_alert_id,), timeout
            ),
        )

    def mark_firing_expected(
        self,
        cost_alert_id: str,
        cost_alert_firing_id: str,
        *,
        note: None | str | Unset = UNSET,
        expected_until_date: datetime.date | None | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertFiringMarkedExpected:
        """Mark cost alert firing expected.

        Acknowledges a firing of a cost alert and leaves a note saying it was expected, dated the last settled
        day the firing measured, on the reports that chart the alert's filter, at most ten; an alert no report
        charts, such as a tag coverage alert, is marked with no note. The alert itself is left as it is. With
        expectedUntilDate the note is left on the whole workspace instead and keeps the alert quiet through
        that day. Refused with 409 conflict when the firing was acknowledged before, unless expectedUntilDate
        gives a new day once the last one has passed. If-Match takes the alert's ETag, since a firing has none
        of its own. Needs a token with `manageCostAlerts` and `updateCostReport` on the workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/firings/{costAlertFiringId}/mark-expected`.

        Args:
            cost_alert_id: The cost alert's ID.
            cost_alert_firing_id: The cost alert firing's ID.
            note: Why the cost was expected, as the text of the note left on the cost reports. Left out, the
                note names the alert. At most 1000 characters.
            expected_until_date: The last day the cost is expected, from today and at most 90 days after the
                day the firing measured. The note is then left on the whole workspace and keeps the alert
                quiet through that day. Left out, the note is left on the cost reports that show the alert's
                cost, and a later rise sets the alert off again.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _MARK_FIRING_EXPECTED,
            ids=(
                cost_alert_id,
                cost_alert_firing_id,
            ),
            json=MarkCostAlertFiringExpectedRequest(
                note=note, expected_until_date=expected_until_date
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def preview(
        self,
        *,
        type_: CostAlertType | str,
        threshold: CostAlertThresholdRequest | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        day_count: int | None | Unset = UNSET,
        condition: CostAlertConditionRequest | Mapping[str, Any] | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        unit_cost: CostAlertUnitCostRequest | Mapping[str, Any] | None | Unset = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        name: None | str | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        message_date: datetime.date | None | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertPreview:
        """Preview cost alert.

        Replays an unsaved alert over the last settled days, 45 unless `day_count` says otherwise and at most
        90, and returns the days it would have fired, the days it stayed silent while already firing, and the
        notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
        can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
        zero. Nothing is saved. A `tagCoverage` alert is refused, and so is a condition on `grossMargin` or
        `commitmentCoverage` and one that compares two costs per unit. A grouped condition is replayed per
        group over its eight largest groups, listed in `groups`; `has_groups_left_out` says whether more
        groups exist, which a created alert evaluates too. `message` is the message the latest notifying day,
        or `message_date`, would have sent through the channel kind `channel_type` names (email unless set),
        in English, from that day's figures; null when no day notifies. `type_` says what the alert watches. A
        `cost` alert measures what its `condition` says and takes `threshold.amount`, or `threshold.percent`
        where the condition compares. A condition on `grossMargin` takes `threshold.percent`, and where it
        compares also `threshold.percentagePoints`. One on `commitmentCoverage` takes `threshold.percent`. One
        on `usage` counts `condition.usageUnit`, and its `threshold.amount` is a quantity of that unit. A
        `tagCoverage` alert is set off once the workspace's tag coverage falls below `threshold.percent`. An
        `anomaly` alert scores each value of `group_by`, which it requires, on the last settled day against
        its own daily pattern as anomaly detection scores spend, and is set off once the cost is above the
        usual daily cost by at least `threshold.amount`, where 0 tells every value that stands out. Needs a
        token with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `POST /v1/cost-alerts/preview`.

        Args:
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern. A `tagCoverage` alert cannot be previewed.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`. Which one the alert takes follows from `type_` and `condition`. Any other
                is refused.
            workspace_id: The workspace to read. Left out, it is the client's `workspace_id`.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Left out, every change counts.
            connection_ids: The connections whose cost counts. Left out or null, all of the workspace's do.
                From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            day_count: How many days to replay, up to the last day whose cost has settled. Left out, it is
                `45`. From 1 to 90.
            condition: What a `cost` alert measures and when it is set off. Required for that kind, refused
                for the others. The preview takes a condition on `cost` or `usage`, or on `unitCost` with
                `comparisonMode` `none`.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. The preview reads the eight largest. Left out or empty, one figure is
                checked. At most 1.
            unit_cost: What the cost is divided by. Required for a condition on `unitCost`, refused for every
                other alert.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it is `false`. The preview judges whole days, so the alert itself can come up to two
                days sooner.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Left out, every cost counts.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to
                90.
            name: The cost alert's name, which the message states. Left out, it is `Preview`.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it is `warning`.
            message_date: The day whose message to show. It has to be a day on which the alert would have been
                sent. Left out, it is the latest one.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none.
                At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. One who cannot see the workspace is left out of the message. Left out, it names
                nobody.
            channel_type: The kind of notification channel to write the message for: `email`, `slack`, `teams`
                or `webhook`. Left out, it is `email`.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. The token also needs
                `viewCostReports` on the workspace. Left out, there is none.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out, it
                is `effective`.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. Left out, there are none. At most 3.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PREVIEW,
            json=PreviewCostAlertRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                day_count=day_count,
                condition=condition,
                group_by=as_list(group_by),
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                name=name,
                severity=severity,
                message_date=message_date,
                message_note=message_note,
                notify_user_id=notify_user_id,
                channel_type=channel_type,
                saved_filter_id=saved_filter_id,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def send_test(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Send cost alert test.

        Queues the alert's message for its channels now, marked a test, with its current figures. The test of
        a `tagCoverage` or `anomaly` alert states its threshold alone. Nothing is recorded, neither an event
        nor a state, so the next crossing sets the alert off as before. 409 when the alert has no channel. An
        organization may send 5 tests an hour; the next is 429. Needs a token with `manageCostAlerts` on the
        workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/test`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SEND_TEST,
            ids=(cost_alert_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def set_access(
        self,
        cost_alert_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set cost alert access.

        Restricts the cost alert to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the cost
        alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `PUT /v1/cost-alerts/{costAlertId}/access`.

        Args:
            cost_alert_id: The cost alert's ID.
            is_restricted: Whether only those the object is shared with, the organization's Owners and its
                service tokens can open it. A restricted folder restricts everything in it too.
            grants: Who the object is shared with, in place of everyone it was shared with before. Required
                when `is_restricted` is `true`, where the grants of a member's token include that member at
                `canManage`. Left out or empty when it is `false`. At most 100.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_ACCESS,
            ids=(cost_alert_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        cost_alert_id: str,
        *,
        name: str | Unset = UNSET,
        type_: CostAlertType | str | Unset = UNSET,
        threshold: CostAlertThresholdRequest | Mapping[str, Any] | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        evaluation_interval_minutes: int | Unset = UNSET,
        condition: None
        | Unset
        | UpdateCostAlertConditionRequest
        | Mapping[str, Any] = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        unit_cost: None
        | Unset
        | UpdateCostAlertUnitCostRequest
        | Mapping[str, Any] = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        notify_on_recovery: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        resumes_at: datetime.datetime | None | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Update cost alert.

        Changes the fields the body names and returns the alert as stored. A field left out keeps its value,
        those of `condition` and `unitCost` too, while `threshold` is replaced whole, and null empties one an
        alert need not have. isEnabled pauses or resumes the alert, resumesAt ends the pause by itself and
        isArchived archives or restores it, in one write with the other fields. The status reads withheld,
        unless it is paused, and notEvaluatedReason and updatedAt null, without viewCosts on the workspace.
        `type_` says what the alert watches. A `cost` alert measures what its `condition` says and takes
        `threshold.amount`, or `threshold.percent` where the condition compares. A condition on `grossMargin`
        takes `threshold.percent`, and where it compares also `threshold.percentagePoints`. One on
        `commitmentCoverage` takes `threshold.percent`. One on `usage` counts `condition.usageUnit`, and its
        `threshold.amount` is a quantity of that unit. A `tagCoverage` alert is set off once the workspace's
        tag coverage falls below `threshold.percent`. An `anomaly` alert scores each value of `group_by`,
        which it requires, on the last settled day against its own daily pattern as anomaly detection scores
        spend, and is set off once the cost is above the usual daily cost by at least `threshold.amount`,
        where 0 tells every value that stands out. Needs a token with `manageCostAlerts` on the workspace.

        It sends `PATCH /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            name: The cost alert's name. Left out, it stays as it is. At most 255 characters.
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern. A new kind needs `threshold` with it and drops the settings only the old one takes.
                Left out, it stays as it is.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`, in place of the current one. Which one the alert takes follows from
                `type_` and `condition`. Any other is refused. Left out, it stays as it is.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Null removes it. Left out, it stays as it is.
            connection_ids: The connections whose cost counts, in place of the current ones. Null counts all
                of the workspace's. Left out, they stay as they are. From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Null removes it. Left out, it stays as it is.
            channel_ids: The notification channels it is sent to, in place of the current ones. An empty list
                removes them all. Left out, they stay as they are. At most 20.
            evaluation_interval_minutes: How many minutes lie between two checks of the alert. Left out, it
                stays as it is. From 15 to 1440.
            condition: What a `cost` alert measures and when it is set off. Only the fields it names change.
                Refused for every other kind, which has null. Left out, it stays as it is.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. An empty list checks one figure, which `anomaly` refuses. Left out, it
                stays as it is. At most 1.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it stays as it is.
            unit_cost: What the cost is divided by. Only the fields it names change. Required for a condition
                on `unitCost` or `grossMargin`, refused for every other alert, which has null. Left out, it
                stays as it is.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it stays as it is.
            notify_on_recovery: Whether the notification channels are also told when it is over, at most once
                a day for the alert or for each value of its grouping. Left out, it stays as it is.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it stays as it is. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Null removes it. Left out, it stays as it is.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Null tells of none. Left out, it stays as it
                is. From 7 to 90.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`, which have
                null. Null measures `effective` again. Left out, it stays as it is.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. An empty list removes them. Left out, they stay as they are. At most 3.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. Null removes it. Left out,
                it stays as it is.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Null removes it. Left out,
                it stays as it is. At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. They have to be able to see the workspace. Null names nobody. Left out, it stays as
                it is.
            is_enabled: Whether the alert is on. `false` pauses it, so it is not checked until it is resumed
                or `resumes_at` passes. Without `resumes_at` it also removes the end an earlier pause had.
                `true` resumes a paused alert and leaves any other as it is. Left out, it stays as it is.
            resumes_at: When the pause ends, after now and at most 7 days ahead. The first check after it
                resumes the alert. Refused unless the alert is paused already or by `is_enabled` in the same
                request. Null keeps a paused alert paused until it is resumed. Left out, it stays as it is.
            is_archived: Whether the alert is archived. An archived alert keeps its firings, is never checked,
                and a list leaves it out unless asked for. `false` brings it back and resumes it, unless
                `is_enabled` is `false` as well. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(cost_alert_id,),
            json=UpdateCostAlertRequest(
                name=name,
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                channel_ids=channel_ids,
                evaluation_interval_minutes=evaluation_interval_minutes,
                condition=condition,
                group_by=as_list(group_by),
                severity=severity,
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                notify_on_recovery=notify_on_recovery,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
                saved_filter_id=saved_filter_id,
                message_note=message_note,
                notify_user_id=notify_user_id,
                is_enabled=is_enabled,
                resumes_at=resumes_at,
                is_archived=is_archived,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCostAlertsResource(AsyncResource):
    """The operations of ``client.cost_alerts``."""

    async def bulk_update(
        self,
        *,
        cost_alert_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertsBulkUpdated:
        """Bulk update cost alerts.

        Changes the fields the body names on up to 100 cost alerts of a workspace, all or none, each as an
        update of that alert alone changes it. It names at least one field. Needs a token with
        `manageCostAlerts` on the workspace.

        It sends `POST /v1/cost-alerts/bulk`.

        Args:
            cost_alert_ids: The cost alerts to change. When one of them is not found, none changes. From 1 to
                100.
            workspace_id: The workspace the cost alerts are in. Left out, it is the client's `workspace_id`.
            is_enabled: Whether the alerts are on. `false` pauses them until they are resumed, `true` resumes
                those that are paused. Left out, each stays as it is.
            is_archived: Whether the alerts are archived. An archived alert keeps its firings and is never
                checked. `false` brings the archived ones back and resumes them, unless `is_enabled` is
                `false` as well. Left out, each stays as it is.
            severity: How urgent the alerts are: `info`, `warning` or `critical`. Left out, each stays as it
                is.
            channel_ids: The notification channels every alert is sent to, in place of its current ones. An
                empty list removes them all. Left out, each keeps its own. At most 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _BULK_UPDATE,
            json=BulkUpdateCostAlertsRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                cost_alert_ids=cost_alert_ids,
                is_enabled=is_enabled,
                is_archived=is_archived,
                severity=severity,
                channel_ids=channel_ids,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def create(
        self,
        *,
        name: str,
        type_: CostAlertType | str,
        threshold: CostAlertThresholdRequest | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        channel_ids: builtins.list[str] | None | Unset = UNSET,
        evaluation_interval_minutes: int | Unset = UNSET,
        condition: CostAlertConditionRequest | Mapping[str, Any] | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        unit_cost: CostAlertUnitCostRequest | Mapping[str, Any] | None | Unset = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        notify_on_recovery: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        resumes_at: datetime.datetime | None | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Create cost alert.

        Creates a new cost alert and returns it as stored. Without viewCosts on the workspace the status reads
        withheld and notEvaluatedReason and updatedAt null. `type_` says what the alert watches. A `cost`
        alert measures what its `condition` says and takes `threshold.amount`, or `threshold.percent` where
        the condition compares. A condition on `grossMargin` takes `threshold.percent`, and where it compares
        also `threshold.percentagePoints`. One on `commitmentCoverage` takes `threshold.percent`. One on
        `usage` counts `condition.usageUnit`, and its `threshold.amount` is a quantity of that unit. A
        `tagCoverage` alert is set off once the workspace's tag coverage falls below `threshold.percent`. An
        `anomaly` alert scores each value of `group_by`, which it requires, on the last settled day against
        its own daily pattern as anomaly detection scores spend, and is set off once the cost is above the
        usual daily cost by at least `threshold.amount`, where 0 tells every value that stands out. Needs a
        token with `manageCostAlerts` on the workspace.

        It sends `POST /v1/cost-alerts`.

        Args:
            name: The cost alert's name. At most 255 characters.
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`. Which one the alert takes follows from `type_` and `condition`. Any other
                is refused.
            workspace_id: The workspace to create the cost alert in. Left out, it is the client's
                `workspace_id`.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Left out, every change counts.
            connection_ids: The connections whose cost counts. Left out or null, all of the workspace's do.
                From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            channel_ids: The notification channels it is sent to. Left out, there are none. At most 20.
            evaluation_interval_minutes: How many minutes lie between two checks of the alert. Left out, it is
                `60`. From 15 to 1440.
            condition: What a `cost` alert measures and when it is set off. Required for that kind, refused
                for the others.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. Left out or empty, one figure is checked. At most 1.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it is `warning`.
            unit_cost: What the cost is divided by. Required for a condition on `unitCost` or `grossMargin`,
                refused for every other alert.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it is `false`.
            notify_on_recovery: Whether the notification channels are also told when it is over, at most once
                a day for the alert or for each value of its grouping. Left out, it is `false`.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Left out, every cost counts.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to
                90.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out, it
                is `effective`.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. Left out, there are none. At most 3.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. Left out, there is none.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none.
                At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. They have to be able to see the workspace. Left out, it names nobody.
            is_enabled: Whether the alert is on. With `false` it starts paused and is not checked until it is
                resumed. Left out, it is `true`.
            resumes_at: When the pause ends, after now and at most 7 days ahead. The first check after it
                resumes the alert. Refused unless `is_enabled` is `false`. Left out, the pause lasts until the
                alert is resumed.
            is_archived: Whether the alert starts archived. An archived alert is never checked, and a list
                leaves it out unless asked for. Left out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateCostAlertRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                channel_ids=channel_ids,
                evaluation_interval_minutes=evaluation_interval_minutes,
                condition=condition,
                group_by=as_list(group_by),
                severity=severity,
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                notify_on_recovery=notify_on_recovery,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
                saved_filter_id=saved_filter_id,
                message_note=message_note,
                notify_user_id=notify_user_id,
                is_enabled=is_enabled,
                resumes_at=resumes_at,
                is_archived=is_archived,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        cost_alert_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete cost alert.

        Deletes a cost alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `DELETE /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(cost_alert_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def duplicate(
        self,
        cost_alert_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Duplicate cost alert.

        Creates a paused copy of a cost alert named "Copy of" it, with its threshold, scope, condition,
        grouping, severity and channels and none of its history, and returns the copy. Without viewCosts on
        the workspace its notEvaluatedReason and updatedAt read null. Needs a token with `manageCostAlerts` on
        the workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/duplicate`.

        Args:
            cost_alert_id: The cost alert's ID.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DUPLICATE,
            ids=(cost_alert_id,),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Get cost alert.

        Returns a specific cost alert. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(cost_alert_id,), timeout=timeout, response_info=response_info
        )

    async def get_access(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Get cost alert access.

        Returns whether the cost alert is restricted and who its grants name. A restricted cost alert is
        reached only by the members, teams or organization a grant names, at Can view, Can edit or Can manage,
        and by the organization's Owners and service tokens; workspace access still bounds every grant. Needs
        Can manage on the cost alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}/access`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_ACCESS,
            ids=(cost_alert_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        include_archived: bool | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostAlert, CostAlertPage]:
        """List cost alerts.

        Returns the cost alerts of a workspace, newest first. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/cost-alerts`.

        Args:
            workspace_id: The workspace whose cost alerts are listed. Left out, it is the client's
                `workspace_id`.
            include_archived: Lists archived alerts too; they are left out by default.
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
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "includeArchived": include_archived,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_firings(
        self,
        cost_alert_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CostAlertFiring, CostAlertFiringPage]:
        """List cost alert firings.

        Lists the times a cost alert was set off, newest first. Needs a token with `viewCosts` on the
        workspace.

        It sends `GET /v1/cost-alerts/{costAlertId}/firings`.

        Args:
            cost_alert_id: The cost alert's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_FIRINGS, {"page": page, "limit": limit}, (cost_alert_id,), timeout
            ),
        )

    async def mark_firing_expected(
        self,
        cost_alert_id: str,
        cost_alert_firing_id: str,
        *,
        note: None | str | Unset = UNSET,
        expected_until_date: datetime.date | None | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertFiringMarkedExpected:
        """Mark cost alert firing expected.

        Acknowledges a firing of a cost alert and leaves a note saying it was expected, dated the last settled
        day the firing measured, on the reports that chart the alert's filter, at most ten; an alert no report
        charts, such as a tag coverage alert, is marked with no note. The alert itself is left as it is. With
        expectedUntilDate the note is left on the whole workspace instead and keeps the alert quiet through
        that day. Refused with 409 conflict when the firing was acknowledged before, unless expectedUntilDate
        gives a new day once the last one has passed. If-Match takes the alert's ETag, since a firing has none
        of its own. Needs a token with `manageCostAlerts` and `updateCostReport` on the workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/firings/{costAlertFiringId}/mark-expected`.

        Args:
            cost_alert_id: The cost alert's ID.
            cost_alert_firing_id: The cost alert firing's ID.
            note: Why the cost was expected, as the text of the note left on the cost reports. Left out, the
                note names the alert. At most 1000 characters.
            expected_until_date: The last day the cost is expected, from today and at most 90 days after the
                day the firing measured. The note is then left on the whole workspace and keeps the alert
                quiet through that day. Left out, the note is left on the cost reports that show the alert's
                cost, and a later rise sets the alert off again.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _MARK_FIRING_EXPECTED,
            ids=(
                cost_alert_id,
                cost_alert_firing_id,
            ),
            json=MarkCostAlertFiringExpectedRequest(
                note=note, expected_until_date=expected_until_date
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def preview(
        self,
        *,
        type_: CostAlertType | str,
        threshold: CostAlertThresholdRequest | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        day_count: int | None | Unset = UNSET,
        condition: CostAlertConditionRequest | Mapping[str, Any] | None | Unset = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        unit_cost: CostAlertUnitCostRequest | Mapping[str, Any] | None | Unset = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        name: None | str | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        message_date: datetime.date | None | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlertPreview:
        """Preview cost alert.

        Replays an unsaved alert over the last settled days, 45 unless `day_count` says otherwise and at most
        90, and returns the days it would have fired, the days it stayed silent while already firing, and the
        notifications it would have sent, one per crossing. It reads today's cost, so cost that arrives late
        can change a past day, and a day it cannot state in the workspace's currency is unmeasured, never
        zero. Nothing is saved. A `tagCoverage` alert is refused, and so is a condition on `grossMargin` or
        `commitmentCoverage` and one that compares two costs per unit. A grouped condition is replayed per
        group over its eight largest groups, listed in `groups`; `has_groups_left_out` says whether more
        groups exist, which a created alert evaluates too. `message` is the message the latest notifying day,
        or `message_date`, would have sent through the channel kind `channel_type` names (email unless set),
        in English, from that day's figures; null when no day notifies. `type_` says what the alert watches. A
        `cost` alert measures what its `condition` says and takes `threshold.amount`, or `threshold.percent`
        where the condition compares. A condition on `grossMargin` takes `threshold.percent`, and where it
        compares also `threshold.percentagePoints`. One on `commitmentCoverage` takes `threshold.percent`. One
        on `usage` counts `condition.usageUnit`, and its `threshold.amount` is a quantity of that unit. A
        `tagCoverage` alert is set off once the workspace's tag coverage falls below `threshold.percent`. An
        `anomaly` alert scores each value of `group_by`, which it requires, on the last settled day against
        its own daily pattern as anomaly detection scores spend, and is set off once the cost is above the
        usual daily cost by at least `threshold.amount`, where 0 tells every value that stands out. Needs a
        token with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `POST /v1/cost-alerts/preview`.

        Args:
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern. A `tagCoverage` alert cannot be previewed.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`. Which one the alert takes follows from `type_` and `condition`. Any other
                is refused.
            workspace_id: The workspace to read. Left out, it is the client's `workspace_id`.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Left out, every change counts.
            connection_ids: The connections whose cost counts. Left out or null, all of the workspace's do.
                From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Left out, all of the workspace's cost does.
            day_count: How many days to replay, up to the last day whose cost has settled. Left out, it is
                `45`. From 1 to 90.
            condition: What a `cost` alert measures and when it is set off. Required for that kind, refused
                for the others. The preview takes a condition on `cost` or `usage`, or on `unitCost` with
                `comparisonMode` `none`.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. The preview reads the eight largest. Left out or empty, one figure is
                checked. At most 1.
            unit_cost: What the cost is divided by. Required for a condition on `unitCost`, refused for every
                other alert.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it is `false`. The preview judges whole days, so the alert itself can come up to two
                days sooner.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it is `1`. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Left out, every cost counts.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Left out, new values are not told. From 7 to
                90.
            name: The cost alert's name, which the message states. Left out, it is `Preview`.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it is `warning`.
            message_date: The day whose message to show. It has to be a day on which the alert would have been
                sent. Left out, it is the latest one.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Left out, there is none.
                At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. One who cannot see the workspace is left out of the message. Left out, it names
                nobody.
            channel_type: The kind of notification channel to write the message for: `email`, `slack`, `teams`
                or `webhook`. Left out, it is `email`.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. The token also needs
                `viewCostReports` on the workspace. Left out, there is none.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`. Left out, it
                is `effective`.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. Left out, there are none. At most 3.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PREVIEW,
            json=PreviewCostAlertRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                day_count=day_count,
                condition=condition,
                group_by=as_list(group_by),
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                name=name,
                severity=severity,
                message_date=message_date,
                message_note=message_note,
                notify_user_id=notify_user_id,
                channel_type=channel_type,
                saved_filter_id=saved_filter_id,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def send_test(
        self,
        cost_alert_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Send cost alert test.

        Queues the alert's message for its channels now, marked a test, with its current figures. The test of
        a `tagCoverage` or `anomaly` alert states its threshold alone. Nothing is recorded, neither an event
        nor a state, so the next crossing sets the alert off as before. 409 when the alert has no channel. An
        organization may send 5 tests an hour; the next is 429. Needs a token with `manageCostAlerts` on the
        workspace.

        It sends `POST /v1/cost-alerts/{costAlertId}/test`.

        Args:
            cost_alert_id: The cost alert's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SEND_TEST,
            ids=(cost_alert_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_access(
        self,
        cost_alert_id: str,
        *,
        is_restricted: bool,
        grants: Sequence[ObjectGrantEntry | Mapping[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ObjectAccess:
        """Set cost alert access.

        Restricts the cost alert to the grants sent, replacing every grant it held, or lifts its restriction
        when `is_restricted` is false, which takes no grants. The grants of a member's token name that member
        at `canManage`; without that grant the answer is 400 validation_failed, whose errors[0] is
        object_access_own_grant_missing with the member's ID in `userId`, and nothing is changed. Each member
        and team named must be an active member or a team of the organization. Needs Can manage on the cost
        alert. Needs a token with `manageCostAlerts` on the workspace.

        It sends `PUT /v1/cost-alerts/{costAlertId}/access`.

        Args:
            cost_alert_id: The cost alert's ID.
            is_restricted: Whether only those the object is shared with, the organization's Owners and its
                service tokens can open it. A restricted folder restricts everything in it too.
            grants: Who the object is shared with, in place of everyone it was shared with before. Required
                when `is_restricted` is `true`, where the grants of a member's token include that member at
                `canManage`. Left out or empty when it is `false`. At most 100.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_ACCESS,
            ids=(cost_alert_id,),
            json=SetObjectAccessRequest(
                is_restricted=is_restricted, grants=as_list(grants)
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        cost_alert_id: str,
        *,
        name: str | Unset = UNSET,
        type_: CostAlertType | str | Unset = UNSET,
        threshold: CostAlertThresholdRequest | Mapping[str, Any] | Unset = UNSET,
        min_amount: decimal.Decimal | str | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        evaluation_interval_minutes: int | Unset = UNSET,
        condition: None
        | Unset
        | UpdateCostAlertConditionRequest
        | Mapping[str, Any] = UNSET,
        group_by: Sequence[ReportGroupingRequest | Mapping[str, Any]] | Unset = UNSET,
        severity: CostAlertSeverity | str | Unset = UNSET,
        unit_cost: None
        | Unset
        | UpdateCostAlertUnitCostRequest
        | Mapping[str, Any] = UNSET,
        include_unsettled_days: bool | Unset = UNSET,
        notify_on_recovery: bool | Unset = UNSET,
        consecutive_days: int | Unset = UNSET,
        min_spend: decimal.Decimal | str | None | Unset = UNSET,
        new_value_days: int | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        blocks: Sequence[CostAlertMessageBlockRequest | Mapping[str, Any]]
        | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        message_note: None | str | Unset = UNSET,
        notify_user_id: None | str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        resumes_at: datetime.datetime | None | Unset = UNSET,
        is_archived: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostAlert:
        """Update cost alert.

        Changes the fields the body names and returns the alert as stored. A field left out keeps its value,
        those of `condition` and `unitCost` too, while `threshold` is replaced whole, and null empties one an
        alert need not have. isEnabled pauses or resumes the alert, resumesAt ends the pause by itself and
        isArchived archives or restores it, in one write with the other fields. The status reads withheld,
        unless it is paused, and notEvaluatedReason and updatedAt null, without viewCosts on the workspace.
        `type_` says what the alert watches. A `cost` alert measures what its `condition` says and takes
        `threshold.amount`, or `threshold.percent` where the condition compares. A condition on `grossMargin`
        takes `threshold.percent`, and where it compares also `threshold.percentagePoints`. One on
        `commitmentCoverage` takes `threshold.percent`. One on `usage` counts `condition.usageUnit`, and its
        `threshold.amount` is a quantity of that unit. A `tagCoverage` alert is set off once the workspace's
        tag coverage falls below `threshold.percent`. An `anomaly` alert scores each value of `group_by`,
        which it requires, on the last settled day against its own daily pattern as anomaly detection scores
        spend, and is set off once the cost is above the usual daily cost by at least `threshold.amount`,
        where 0 tells every value that stands out. Needs a token with `manageCostAlerts` on the workspace.

        It sends `PATCH /v1/cost-alerts/{costAlertId}`.

        Args:
            cost_alert_id: The cost alert's ID.
            name: The cost alert's name. Left out, it stays as it is. At most 255 characters.
            type_: What the alert watches: `cost`, the figure `condition` describes, `tagCoverage`, the
                workspace's tag coverage falling under a percent, or `anomaly`, a day out of a value's usual
                pattern. A new kind needs `threshold` with it and drops the settings only the old one takes.
                Left out, it stays as it is.
            threshold: The figure that sets the alert off, as exactly one of `amount`, `percent` and
                `percentagePoints`, in place of the current one. Which one the alert takes follows from
                `type_` and `condition`. Any other is refused. Left out, it stays as it is.
            min_amount: The smallest change worth an alert, in the alert's currency, in `usageUnit` for a
                condition on `usage`, or in percentage points for one on `grossMargin`. Only a condition that
                compares and has a threshold in percent takes one. Above 0, below 10^20 and with at most 8
                decimal places. Null removes it. Left out, it stays as it is.
            connection_ids: The connections whose cost counts, in place of the current ones. Null counts all
                of the workspace's. Left out, they stay as they are. From 1 to 100.
            filter_: Which cost counts, as CQL such as `costs.provider = 'aws'` or as the cost filter
                document. Null removes it. Left out, it stays as it is.
            channel_ids: The notification channels it is sent to, in place of the current ones. An empty list
                removes them all. Left out, they stay as they are. At most 20.
            evaluation_interval_minutes: How many minutes lie between two checks of the alert. Left out, it
                stays as it is. From 15 to 1440.
            condition: What a `cost` alert measures and when it is set off. Only the fields it names change.
                Refused for every other kind, which has null. Left out, it stays as it is.
            group_by: The dimension whose values are checked one by one, each setting the alert off on its
                own. Required for `anomaly`, and otherwise only for a condition on cost without `daysOfWeek`
                or a second filter. An empty list checks one figure, which `anomaly` refuses. Left out, it
                stays as it is. At most 1.
            severity: How urgent the alert is: `info`, `warning` or `critical`. Its messages and webhooks say
                so. Left out, it stays as it is.
            unit_cost: What the cost is divided by. Only the fields it names change. Required for a condition
                on `unitCost` or `grossMargin`, refused for every other alert, which has null. Left out, it
                stays as it is.
            include_unsettled_days: Whether yesterday and today are checked too, while their cost is still
                arriving, so a rise is told sooner. Only the cost that has arrived counts. Taken by `anomaly`
                and by a condition on `cost` whose direction is `increases` and that has no second filter.
                Left out, it stays as it is.
            notify_on_recovery: Whether the notification channels are also told when it is over, at most once
                a day for the alert or for each value of its grouping. Left out, it stays as it is.
            consecutive_days: On how many days in a row the threshold has to be crossed before it sets the
                alert off. An `anomaly` alert takes only `1`. Left out, it stays as it is. From 1 to 6.
            min_spend: The smallest cost worth an alert, in the alert's currency. The larger of the two costs
                compared has to reach it, for each value of the grouping on its own. Only a condition on
                `cost` that compares and has a threshold in percent takes one. Above 0, below 10^20 and with
                at most 8 decimal places. Null removes it. Left out, it stays as it is.
            new_value_days: After how many days without cost a value counts as new again, so that an `anomaly`
                alert tells of it. Every other kind refuses it. Null tells of none. Left out, it stays as it
                is. From 7 to 90.
            cost_basis: Which cost the alert measures: `billed`, `effective`, `list` or `contracted`. Refused
                for `tagCoverage`, `anomaly` and a condition on `commitmentCoverage` or `usage`, which have
                null. Null measures `effective` again. Left out, it stays as it is.
            blocks: The breakdowns the message adds after its figures, in order: `topGroups` for the largest
                groups, and `changes` for what changed most, which only an alert that compares two windows
                takes. An empty list removes them. Left out, they stay as they are. At most 3.
            saved_filter_id: The saved filter the cost is read through, on top of the alert's own filter. A
                later change to the saved filter changes what the alert measures. Null removes it. Left out,
                it stays as it is.
            message_note: A note for the message the alert sends, on one line. Everyone who reads the channel
                sees it. Spaces around it are dropped, and an empty one is refused. Null removes it. Left out,
                it stays as it is. At most 300 characters.
            notify_user_id: The member the message names, and mentions in Slack when they linked their
                account. They have to be able to see the workspace. Null names nobody. Left out, it stays as
                it is.
            is_enabled: Whether the alert is on. `false` pauses it, so it is not checked until it is resumed
                or `resumes_at` passes. Without `resumes_at` it also removes the end an earlier pause had.
                `true` resumes a paused alert and leaves any other as it is. Left out, it stays as it is.
            resumes_at: When the pause ends, after now and at most 7 days ahead. The first check after it
                resumes the alert. Refused unless the alert is paused already or by `is_enabled` in the same
                request. Null keeps a paused alert paused until it is resumed. Left out, it stays as it is.
            is_archived: Whether the alert is archived. An archived alert keeps its firings, is never checked,
                and a list leaves it out unless asked for. `false` brings it back and resumes it, unless
                `is_enabled` is `false` as well. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(cost_alert_id,),
            json=UpdateCostAlertRequest(
                name=name,
                type_=type_,
                threshold=threshold,
                min_amount=min_amount,
                connection_ids=connection_ids,
                filter_=filter_,
                channel_ids=channel_ids,
                evaluation_interval_minutes=evaluation_interval_minutes,
                condition=condition,
                group_by=as_list(group_by),
                severity=severity,
                unit_cost=unit_cost,
                include_unsettled_days=include_unsettled_days,
                notify_on_recovery=notify_on_recovery,
                consecutive_days=consecutive_days,
                min_spend=min_spend,
                new_value_days=new_value_days,
                cost_basis=cost_basis,
                blocks=as_list(blocks),
                saved_filter_id=saved_filter_id,
                message_note=message_note,
                notify_user_id=notify_user_id,
                is_enabled=is_enabled,
                resumes_at=resumes_at,
                is_archived=is_archived,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
