"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.bulk_update_report_schedules_request import (
    BulkUpdateReportSchedulesRequest,
)
from ..models.create_report_schedule_request import CreateReportScheduleRequest
from ..models.day_of_week import DayOfWeek
from ..models.message_language import MessageLanguage
from ..models.notification_channel_type import NotificationChannelType
from ..models.preview_report_schedule_request import PreviewReportScheduleRequest
from ..models.report_schedule import ReportSchedule
from ..models.report_schedule_block_request import ReportScheduleBlockRequest
from ..models.report_schedule_frequency import ReportScheduleFrequency
from ..models.report_schedule_page import ReportSchedulePage
from ..models.report_schedule_preview import ReportSchedulePreview
from ..models.report_schedule_run import ReportScheduleRun
from ..models.report_schedule_run_page import ReportScheduleRunPage
from ..models.report_schedule_run_resent import ReportScheduleRunResent
from ..models.report_schedules_bulk_updated import ReportSchedulesBulkUpdated
from ..models.resend_report_schedule_run_request import ResendReportScheduleRunRequest
from ..models.update_report_schedule_request import UpdateReportScheduleRequest
from ..models.week_of_month import WeekOfMonth
from ..types import UNSET, Unset

_BULK_UPDATE: Operation[ReportSchedulesBulkUpdated] = Operation(
    "report_schedules.bulk_update",
    "POST",
    "/v1/report-schedules/bulk",
    {200: ReportSchedulesBulkUpdated.from_dict},
)
_CREATE: Operation[ReportSchedule] = Operation(
    "report_schedules.create",
    "POST",
    "/v1/report-schedules",
    {201: ReportSchedule.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "report_schedules.delete", "DELETE", "/v1/report-schedules/{reportScheduleId}", {}
)
_DUPLICATE: Operation[ReportSchedule] = Operation(
    "report_schedules.duplicate",
    "POST",
    "/v1/report-schedules/{reportScheduleId}/duplicate",
    {201: ReportSchedule.from_dict},
    idempotent=True,
    versioned=True,
)
_GET: Operation[ReportSchedule] = Operation(
    "report_schedules.get",
    "GET",
    "/v1/report-schedules/{reportScheduleId}",
    {200: ReportSchedule.from_dict},
    versioned=True,
)
_GET_RUN_MESSAGE: Operation[ReportSchedulePreview] = Operation(
    "report_schedules.get_run_message",
    "GET",
    "/v1/report-schedules/{reportScheduleId}/runs/{runId}/message",
    {200: ReportSchedulePreview.from_dict},
)
_LIST: Operation[ReportSchedulePage] = Operation(
    "report_schedules.list",
    "GET",
    "/v1/report-schedules",
    {200: ReportSchedulePage.from_dict},
    largest_page=100,
)
_LIST_RUNS: Operation[ReportScheduleRunPage] = Operation(
    "report_schedules.list_runs",
    "GET",
    "/v1/report-schedules/{reportScheduleId}/runs",
    {200: ReportScheduleRunPage.from_dict},
    largest_page=100,
)
_PREVIEW: Operation[ReportSchedulePreview] = Operation(
    "report_schedules.preview",
    "POST",
    "/v1/report-schedules/preview",
    {200: ReportSchedulePreview.from_dict},
)
_RESEND_RUN: Operation[ReportScheduleRunResent] = Operation(
    "report_schedules.resend_run",
    "POST",
    "/v1/report-schedules/{reportScheduleId}/runs/{runId}/resend",
    {202: ReportScheduleRunResent.from_dict},
)
_SEND: Operation[ReportSchedule] = Operation(
    "report_schedules.send",
    "POST",
    "/v1/report-schedules/{reportScheduleId}/send",
    {202: ReportSchedule.from_dict},
)
_UPDATE: Operation[ReportSchedule] = Operation(
    "report_schedules.update",
    "PATCH",
    "/v1/report-schedules/{reportScheduleId}",
    {200: ReportSchedule.from_dict},
    versioned=True,
)


class ReportSchedulesResource(Resource):
    """The operations of ``client.report_schedules``."""

    def bulk_update(
        self,
        *,
        report_schedule_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulesBulkUpdated:
        """Bulk update report schedules.

        Changes the fields the body names on up to 100 report schedules of a workspace, all or none, each as
        an update of that report schedule alone changes it. It names at least one field. Needs a token with
        `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too to change
        the channels of a schedule with a savings block or whose dashboard shows a savings view.

        It sends `POST /v1/report-schedules/bulk`.

        Args:
            report_schedule_ids: The report schedules to change. When one of them is not found, none changes.
                From 1 to 100.
            workspace_id: The workspace the report schedules are in. Left out, it is the client's
                `workspace_id`.
            is_enabled: Whether the report schedules are on. While one is off, no delivery of it is planned.
                Left out, each stays as it is.
            channel_ids: The email, Slack or Teams notification channels every report schedule is sent to, in
                place of its current ones. Left out, each keeps its own. 1 to 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _BULK_UPDATE,
            json=BulkUpdateReportSchedulesRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                report_schedule_ids=report_schedule_ids,
                is_enabled=is_enabled,
                channel_ids=channel_ids,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def create(
        self,
        *,
        name: str,
        frequency: ReportScheduleFrequency | str,
        channel_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        dashboard_id: None | str | Unset = UNSET,
        delivery_hour: int | Unset = UNSET,
        time_zone: None | str | Unset = UNSET,
        day_of_week: DayOfWeek | str | None | Unset = UNSET,
        day_of_month: int | None | Unset = UNSET,
        week_of_month: None | Unset | WeekOfMonth | str = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Create report schedule.

        Schedules a delivery of a cost report or of a dashboard, whichever one of costReportId and dashboardId
        the body names, to email, Slack or Teams channels. A cost report takes blocks. A dashboard goes as
        each widget's figure and a link to the dashboard, and blocks for it are refused with 400. A restricted
        cost report or dashboard needs Can manage, else it is refused with 403 object_not_shared. Needs a
        token with `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too
        for a savings block, over the view its savingsViewId names, and when the dashboard shows a savings
        view.

        It sends `POST /v1/report-schedules`.

        Args:
            name: The report schedule's name. At most 200 characters.
            frequency: How often it is sent: `daily`, `weekdays` (Monday to Friday), `weekly`, `monthly`, or
                `onDemand` for only when someone asks.
            channel_ids: The email, Slack or Teams notification channels it is sent to. 1 to 20.
            workspace_id: The workspace to create the report schedule in. Left out, it is the client's
                `workspace_id`.
            cost_report_id: The cost report to send. Give this or `dashboard_id`, not both.
            dashboard_id: The dashboard to send, as each widget's figure and a link to the dashboard. Give
                this or `cost_report_id`, not both.
            delivery_hour: The hour of the day it is sent at, in `time_zone`. Left out, it is `9`. From 0 to
                23.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it is the
                workspace's.
            day_of_week: The weekday a `weekly` schedule is sent on, or a `monthly` one together with
                `week_of_month`. Left out, a `weekly` one is sent on `monday`.
            day_of_month: The day of the month a `monthly` schedule is sent on. Left out with no
                `week_of_month`, it is the first. From 1 to 28.
            week_of_month: The week of the month a `monthly` schedule is sent in, on `day_of_week`: `first`,
                `second`, `third`, `fourth` or `last`. Refused beside `day_of_month`.
            blocks: The message's sections, in order. Left out or empty, it is the standard message. Refused
                for a dashboard. At most 10, of which at most 3 are `changes`.
            is_enabled: Whether the report schedule is on. While it is off, no delivery is planned. Left out,
                it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateReportScheduleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                frequency=frequency,
                channel_ids=channel_ids,
                cost_report_id=cost_report_id,
                dashboard_id=dashboard_id,
                delivery_hour=delivery_hour,
                time_zone=time_zone,
                day_of_week=day_of_week,
                day_of_month=day_of_month,
                week_of_month=week_of_month,
                blocks=as_list(blocks),
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        report_schedule_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete report schedule.

        Deletes a report schedule. Needs a token with `manageReportSchedules` on the workspace.

        It sends `DELETE /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(report_schedule_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def duplicate(
        self,
        report_schedule_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Duplicate report schedule.

        Copies a report schedule with what it delivers, its times, channels and blocks, named "Copy of" and
        its name. The copy is paused and has never been sent, so it can be tried with a send now before it is
        turned on with isEnabled. Needs a token with `manageReportSchedules` on the workspace for every
        request, and `viewSavingsFindings` too when the original has a savings block or its dashboard shows a
        savings view.

        It sends `POST /v1/report-schedules/{reportScheduleId}/duplicate`.

        Args:
            report_schedule_id: The report schedule's ID.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DUPLICATE,
            ids=(report_schedule_id,),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        report_schedule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Get report schedule.

        Returns a specific report schedule. Needs a token with `viewReportSchedules` on the workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(report_schedule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_run_message(
        self,
        report_schedule_id: str,
        run_id: str,
        *,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        language: MessageLanguage | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulePreview:
        """Get report schedule run message.

        What one run of the last 30 days sent, as the blocks the channel type `channel_type` shows, with the
        figures the run carried, never today's. `figures` holds what a summary block states. When the run sent
        the report's link alone, `is_link_only` is true and `blocks` is empty. A run no longer kept is not
        found, and one read through a restricted tag key is refused with 403 tag_key_restricted to a token
        without manageTagKeys. Needs a token with `viewReportSchedules` and `viewCosts` on the workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}/runs/{runId}/message`.

        Args:
            report_schedule_id: The report schedule's ID.
            run_id: The run's ID, as the runs list names it.
            channel_type: The channel type to show the run as; when omitted, email if the run reached an email
                channel, else its first channel's type.
            language: The language an email reads in. Left out, it is `en`. Slack and Teams messages are
                always in English.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_RUN_MESSAGE,
            ids=(
                report_schedule_id,
                run_id,
            ),
            query={"channelType": channel_type, "language": language},
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        dashboard_id: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[ReportSchedule, ReportSchedulePage]:
        """List report schedules.

        Returns a workspace's report schedules, newest first, of cost reports and dashboards alike, or those
        of the one costReportId or dashboardId names. A schedule of a report or dashboard the token may not
        open is left out. Needs a token with `viewReportSchedules` on the workspace.

        It sends `GET /v1/report-schedules`.

        Args:
            workspace_id: The workspace whose report schedules are listed. Left out, it is the client's
                `workspace_id`.
            cost_report_id: Only the schedules of this cost report. Give this or `dashboard_id`, not both.
            dashboard_id: Only the schedules of this dashboard. Give this or `cost_report_id`, not both.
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
                    "costReportId": cost_report_id,
                    "dashboardId": dashboard_id,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_runs(
        self,
        report_schedule_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[ReportScheduleRun, ReportScheduleRunPage]:
        """List report schedule runs.

        The schedule's runs of the last 30 days, newest first, at most 100 in all: each scheduled or requested
        send, with what happened at every channel it went to. Needs a token with `viewReportSchedules` on the
        workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}/runs`.

        Args:
            report_schedule_id: The report schedule's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_RUNS,
                {"page": page, "limit": limit},
                (report_schedule_id,),
                timeout,
            ),
        )

    def preview(
        self,
        *,
        cost_report_id: str,
        frequency: ReportScheduleFrequency | str,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        time_zone: None | str | Unset = UNSET,
        language: MessageLanguage | str | None | Unset = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulePreview:
        """Preview report schedule.

        Reads the message a report schedule of a cost report with these options would send now, its first
        send, and returns it as the blocks the channel type `channel_type` shows, in order: each block's title
        and text, or for a schedule without blocks the summary, the report's largest groups and the alerts
        that fired. `figures` holds what a summary block states. Slack blocks are cut to the 3,000 characters
        a section takes. An email is written in `language`, Slack and Teams in English. When the report does
        not read, `is_link_only` is true, as the delivery would carry the report's link alone. Nothing is
        saved or sent. Needs a token with `viewReportSchedules` on the workspace for every preview,
        `viewCosts` for every preview, `viewCostReports` for every preview, and `viewSavingsFindings` too for
        a savings block, over the view its savingsViewId names.

        It sends `POST /v1/report-schedules/preview`.

        Args:
            cost_report_id: The cost report the message is about. Required.
            frequency: How often it would be sent: `daily`, `weekdays` (Monday to Friday), `weekly`,
                `monthly`, or `onDemand` for only when someone asks.
            channel_type: The kind of notification channel to write the message for: `email`, `slack` or
                `teams`. `webhook` has no preview. Left out, it is `email`.
            name: The report schedule's name, which the message states. Left out, it is the cost report's
                name. At most 200 characters.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it is the
                workspace's.
            language: The language of the message, `en` or `de`. Slack and Teams messages are always in
                English. Left out, it is `en`.
            blocks: The message's sections, in order. Left out or empty, it is the standard message. At most
                10, of which at most 3 are `changes`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PREVIEW,
            json=PreviewReportScheduleRequest(
                cost_report_id=cost_report_id,
                frequency=frequency,
                channel_type=channel_type,
                name=name,
                time_zone=time_zone,
                language=language,
                blocks=as_list(blocks),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def resend_run(
        self,
        report_schedule_id: str,
        run_id: str,
        *,
        channel_ids: builtins.list[str] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportScheduleRunResent:
        """Resend report schedule run.

        Sends a run again. Without channelIds, every failed delivery of the run is sent again under the key
        its receiver deduplicates by. With channelIds, only those channels: each one's failed delivery, and
        the run's own figures to a channel the run never reached. A channel named that is switched off or
        deleted answers 404. 409 when nothing in the run failed or is missing from the channels named. Resends
        and sends now share a budget of 10 an hour per organization; the next is 429. Needs a token with
        `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too when the run
        listed savings findings.

        It sends `POST /v1/report-schedules/{reportScheduleId}/runs/{runId}/resend`.

        Args:
            report_schedule_id: The report schedule's ID.
            run_id: The run's ID, as the runs list names it.
            channel_ids: The notification channels to send the run's message to again: those it failed to
                reach and those it was never sent to. Left out, it goes to every channel it failed to reach.
                An empty list is refused. At most 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _RESEND_RUN,
            ids=(
                report_schedule_id,
                run_id,
            ),
            json=ResendReportScheduleRunRequest(channel_ids=channel_ids).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def send(
        self,
        report_schedule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Send report schedule now.

        Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
        channel the schedule names. Its times and the last scheduled send stay as they are, and a paused or
        `onDemand` schedule can be sent too. 409 while an earlier send now is still waiting, or when the
        schedule names no channel. Sends now and resends share a budget of 10 an hour per organization; the
        next is 429. Needs a token with `manageReportSchedules` on the workspace for every request, and
        `viewSavingsFindings` too when the schedule has a savings block or its dashboard shows a savings view.

        It sends `POST /v1/report-schedules/{reportScheduleId}/send`.

        Args:
            report_schedule_id: The report schedule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SEND,
            ids=(report_schedule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        report_schedule_id: str,
        *,
        name: str | Unset = UNSET,
        frequency: ReportScheduleFrequency | str | Unset = UNSET,
        delivery_hour: int | Unset = UNSET,
        time_zone: str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        day_of_week: DayOfWeek | str | None | Unset = UNSET,
        day_of_month: int | None | Unset = UNSET,
        week_of_month: None | Unset | WeekOfMonth | str = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Update report schedule.

        Changes the fields the body names and returns the schedule as stored. A field left out keeps its
        value, an empty blocks returns to the standard message, null is taken for a day the schedule does not
        have, and it is refused for every other field. isEnabled pauses or resumes it, in one write with the
        other fields. What it delivers cannot change, and a dashboard's schedule refuses blocks with 400.
        Needs a token with `manageReportSchedules` on the workspace for every request, and
        `viewSavingsFindings` too for a savings block, over the view its savingsViewId names, and to change
        the channels of a schedule that has one or whose dashboard shows a savings view.

        It sends `PATCH /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            name: The report schedule's name. Left out, it stays as it is. At most 200 characters.
            frequency: How often it is sent: `daily`, `weekdays` (Monday to Friday), `weekly`, `monthly`, or
                `onDemand` for only when someone asks. Left out, it stays as it is.
            delivery_hour: The hour of the day it is sent at, in `time_zone`. Left out, it stays as it is.
                From 0 to 23.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it stays as
                it is.
            channel_ids: The email, Slack or Teams notification channels it is sent to. Left out, they stay as
                they are. 1 to 20.
            day_of_week: The weekday a `weekly` schedule is sent on, or a `monthly` one together with
                `week_of_month`. Null is taken only for a schedule that has no weekday. Left out, it stays as
                it is.
            day_of_month: The day of the month a `monthly` schedule is sent on, in place of a week of the
                month. Null is taken only for a schedule that has no day of the month. Left out, it stays as
                it is. From 1 to 28.
            week_of_month: The week of the month a `monthly` schedule is sent in, on `day_of_week`: `first`,
                `second`, `third`, `fourth` or `last`. It takes the place of a day of the month. Null is taken
                only for a schedule that has no week of the month. Left out, it stays as it is.
            blocks: The message's sections, in order. An empty list returns to the standard message. Left out,
                they stay as they are. A dashboard takes none. At most 10, of which at most 3 are `changes`.
            is_enabled: Whether the report schedule is on. While it is off, no delivery is planned. Left out,
                it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(report_schedule_id,),
            json=UpdateReportScheduleRequest(
                name=name,
                frequency=frequency,
                delivery_hour=delivery_hour,
                time_zone=time_zone,
                channel_ids=channel_ids,
                day_of_week=day_of_week,
                day_of_month=day_of_month,
                week_of_month=week_of_month,
                blocks=as_list(blocks),
                is_enabled=is_enabled,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncReportSchedulesResource(AsyncResource):
    """The operations of ``client.report_schedules``."""

    async def bulk_update(
        self,
        *,
        report_schedule_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulesBulkUpdated:
        """Bulk update report schedules.

        Changes the fields the body names on up to 100 report schedules of a workspace, all or none, each as
        an update of that report schedule alone changes it. It names at least one field. Needs a token with
        `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too to change
        the channels of a schedule with a savings block or whose dashboard shows a savings view.

        It sends `POST /v1/report-schedules/bulk`.

        Args:
            report_schedule_ids: The report schedules to change. When one of them is not found, none changes.
                From 1 to 100.
            workspace_id: The workspace the report schedules are in. Left out, it is the client's
                `workspace_id`.
            is_enabled: Whether the report schedules are on. While one is off, no delivery of it is planned.
                Left out, each stays as it is.
            channel_ids: The email, Slack or Teams notification channels every report schedule is sent to, in
                place of its current ones. Left out, each keeps its own. 1 to 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _BULK_UPDATE,
            json=BulkUpdateReportSchedulesRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                report_schedule_ids=report_schedule_ids,
                is_enabled=is_enabled,
                channel_ids=channel_ids,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def create(
        self,
        *,
        name: str,
        frequency: ReportScheduleFrequency | str,
        channel_ids: builtins.list[str],
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        dashboard_id: None | str | Unset = UNSET,
        delivery_hour: int | Unset = UNSET,
        time_zone: None | str | Unset = UNSET,
        day_of_week: DayOfWeek | str | None | Unset = UNSET,
        day_of_month: int | None | Unset = UNSET,
        week_of_month: None | Unset | WeekOfMonth | str = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Create report schedule.

        Schedules a delivery of a cost report or of a dashboard, whichever one of costReportId and dashboardId
        the body names, to email, Slack or Teams channels. A cost report takes blocks. A dashboard goes as
        each widget's figure and a link to the dashboard, and blocks for it are refused with 400. A restricted
        cost report or dashboard needs Can manage, else it is refused with 403 object_not_shared. Needs a
        token with `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too
        for a savings block, over the view its savingsViewId names, and when the dashboard shows a savings
        view.

        It sends `POST /v1/report-schedules`.

        Args:
            name: The report schedule's name. At most 200 characters.
            frequency: How often it is sent: `daily`, `weekdays` (Monday to Friday), `weekly`, `monthly`, or
                `onDemand` for only when someone asks.
            channel_ids: The email, Slack or Teams notification channels it is sent to. 1 to 20.
            workspace_id: The workspace to create the report schedule in. Left out, it is the client's
                `workspace_id`.
            cost_report_id: The cost report to send. Give this or `dashboard_id`, not both.
            dashboard_id: The dashboard to send, as each widget's figure and a link to the dashboard. Give
                this or `cost_report_id`, not both.
            delivery_hour: The hour of the day it is sent at, in `time_zone`. Left out, it is `9`. From 0 to
                23.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it is the
                workspace's.
            day_of_week: The weekday a `weekly` schedule is sent on, or a `monthly` one together with
                `week_of_month`. Left out, a `weekly` one is sent on `monday`.
            day_of_month: The day of the month a `monthly` schedule is sent on. Left out with no
                `week_of_month`, it is the first. From 1 to 28.
            week_of_month: The week of the month a `monthly` schedule is sent in, on `day_of_week`: `first`,
                `second`, `third`, `fourth` or `last`. Refused beside `day_of_month`.
            blocks: The message's sections, in order. Left out or empty, it is the standard message. Refused
                for a dashboard. At most 10, of which at most 3 are `changes`.
            is_enabled: Whether the report schedule is on. While it is off, no delivery is planned. Left out,
                it is `true`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateReportScheduleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                frequency=frequency,
                channel_ids=channel_ids,
                cost_report_id=cost_report_id,
                dashboard_id=dashboard_id,
                delivery_hour=delivery_hour,
                time_zone=time_zone,
                day_of_week=day_of_week,
                day_of_month=day_of_month,
                week_of_month=week_of_month,
                blocks=as_list(blocks),
                is_enabled=is_enabled,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        report_schedule_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete report schedule.

        Deletes a report schedule. Needs a token with `manageReportSchedules` on the workspace.

        It sends `DELETE /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(report_schedule_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def duplicate(
        self,
        report_schedule_id: str,
        *,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Duplicate report schedule.

        Copies a report schedule with what it delivers, its times, channels and blocks, named "Copy of" and
        its name. The copy is paused and has never been sent, so it can be tried with a send now before it is
        turned on with isEnabled. Needs a token with `manageReportSchedules` on the workspace for every
        request, and `viewSavingsFindings` too when the original has a savings block or its dashboard shows a
        savings view.

        It sends `POST /v1/report-schedules/{reportScheduleId}/duplicate`.

        Args:
            report_schedule_id: The report schedule's ID.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DUPLICATE,
            ids=(report_schedule_id,),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        report_schedule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Get report schedule.

        Returns a specific report schedule. Needs a token with `viewReportSchedules` on the workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(report_schedule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_run_message(
        self,
        report_schedule_id: str,
        run_id: str,
        *,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        language: MessageLanguage | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulePreview:
        """Get report schedule run message.

        What one run of the last 30 days sent, as the blocks the channel type `channel_type` shows, with the
        figures the run carried, never today's. `figures` holds what a summary block states. When the run sent
        the report's link alone, `is_link_only` is true and `blocks` is empty. A run no longer kept is not
        found, and one read through a restricted tag key is refused with 403 tag_key_restricted to a token
        without manageTagKeys. Needs a token with `viewReportSchedules` and `viewCosts` on the workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}/runs/{runId}/message`.

        Args:
            report_schedule_id: The report schedule's ID.
            run_id: The run's ID, as the runs list names it.
            channel_type: The channel type to show the run as; when omitted, email if the run reached an email
                channel, else its first channel's type.
            language: The language an email reads in. Left out, it is `en`. Slack and Teams messages are
                always in English.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_RUN_MESSAGE,
            ids=(
                report_schedule_id,
                run_id,
            ),
            query={"channelType": channel_type, "language": language},
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        cost_report_id: None | str | Unset = UNSET,
        dashboard_id: None | str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[ReportSchedule, ReportSchedulePage]:
        """List report schedules.

        Returns a workspace's report schedules, newest first, of cost reports and dashboards alike, or those
        of the one costReportId or dashboardId names. A schedule of a report or dashboard the token may not
        open is left out. Needs a token with `viewReportSchedules` on the workspace.

        It sends `GET /v1/report-schedules`.

        Args:
            workspace_id: The workspace whose report schedules are listed. Left out, it is the client's
                `workspace_id`.
            cost_report_id: Only the schedules of this cost report. Give this or `dashboard_id`, not both.
            dashboard_id: Only the schedules of this dashboard. Give this or `cost_report_id`, not both.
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
                    "costReportId": cost_report_id,
                    "dashboardId": dashboard_id,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_runs(
        self,
        report_schedule_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[ReportScheduleRun, ReportScheduleRunPage]:
        """List report schedule runs.

        The schedule's runs of the last 30 days, newest first, at most 100 in all: each scheduled or requested
        send, with what happened at every channel it went to. Needs a token with `viewReportSchedules` on the
        workspace.

        It sends `GET /v1/report-schedules/{reportScheduleId}/runs`.

        Args:
            report_schedule_id: The report schedule's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_RUNS,
                {"page": page, "limit": limit},
                (report_schedule_id,),
                timeout,
            ),
        )

    async def preview(
        self,
        *,
        cost_report_id: str,
        frequency: ReportScheduleFrequency | str,
        channel_type: None | NotificationChannelType | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        time_zone: None | str | Unset = UNSET,
        language: MessageLanguage | str | None | Unset = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedulePreview:
        """Preview report schedule.

        Reads the message a report schedule of a cost report with these options would send now, its first
        send, and returns it as the blocks the channel type `channel_type` shows, in order: each block's title
        and text, or for a schedule without blocks the summary, the report's largest groups and the alerts
        that fired. `figures` holds what a summary block states. Slack blocks are cut to the 3,000 characters
        a section takes. An email is written in `language`, Slack and Teams in English. When the report does
        not read, `is_link_only` is true, as the delivery would carry the report's link alone. Nothing is
        saved or sent. Needs a token with `viewReportSchedules` on the workspace for every preview,
        `viewCosts` for every preview, `viewCostReports` for every preview, and `viewSavingsFindings` too for
        a savings block, over the view its savingsViewId names.

        It sends `POST /v1/report-schedules/preview`.

        Args:
            cost_report_id: The cost report the message is about. Required.
            frequency: How often it would be sent: `daily`, `weekdays` (Monday to Friday), `weekly`,
                `monthly`, or `onDemand` for only when someone asks.
            channel_type: The kind of notification channel to write the message for: `email`, `slack` or
                `teams`. `webhook` has no preview. Left out, it is `email`.
            name: The report schedule's name, which the message states. Left out, it is the cost report's
                name. At most 200 characters.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it is the
                workspace's.
            language: The language of the message, `en` or `de`. Slack and Teams messages are always in
                English. Left out, it is `en`.
            blocks: The message's sections, in order. Left out or empty, it is the standard message. At most
                10, of which at most 3 are `changes`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PREVIEW,
            json=PreviewReportScheduleRequest(
                cost_report_id=cost_report_id,
                frequency=frequency,
                channel_type=channel_type,
                name=name,
                time_zone=time_zone,
                language=language,
                blocks=as_list(blocks),
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def resend_run(
        self,
        report_schedule_id: str,
        run_id: str,
        *,
        channel_ids: builtins.list[str] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportScheduleRunResent:
        """Resend report schedule run.

        Sends a run again. Without channelIds, every failed delivery of the run is sent again under the key
        its receiver deduplicates by. With channelIds, only those channels: each one's failed delivery, and
        the run's own figures to a channel the run never reached. A channel named that is switched off or
        deleted answers 404. 409 when nothing in the run failed or is missing from the channels named. Resends
        and sends now share a budget of 10 an hour per organization; the next is 429. Needs a token with
        `manageReportSchedules` on the workspace for every request, and `viewSavingsFindings` too when the run
        listed savings findings.

        It sends `POST /v1/report-schedules/{reportScheduleId}/runs/{runId}/resend`.

        Args:
            report_schedule_id: The report schedule's ID.
            run_id: The run's ID, as the runs list names it.
            channel_ids: The notification channels to send the run's message to again: those it failed to
                reach and those it was never sent to. Left out, it goes to every channel it failed to reach.
                An empty list is refused. At most 20.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _RESEND_RUN,
            ids=(
                report_schedule_id,
                run_id,
            ),
            json=ResendReportScheduleRunRequest(channel_ids=channel_ids).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def send(
        self,
        report_schedule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Send report schedule now.

        Asks for one delivery outside the schedule, sent within five minutes as a run of its own to every
        channel the schedule names. Its times and the last scheduled send stay as they are, and a paused or
        `onDemand` schedule can be sent too. 409 while an earlier send now is still waiting, or when the
        schedule names no channel. Sends now and resends share a budget of 10 an hour per organization; the
        next is 429. Needs a token with `manageReportSchedules` on the workspace for every request, and
        `viewSavingsFindings` too when the schedule has a savings block or its dashboard shows a savings view.

        It sends `POST /v1/report-schedules/{reportScheduleId}/send`.

        Args:
            report_schedule_id: The report schedule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SEND,
            ids=(report_schedule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        report_schedule_id: str,
        *,
        name: str | Unset = UNSET,
        frequency: ReportScheduleFrequency | str | Unset = UNSET,
        delivery_hour: int | Unset = UNSET,
        time_zone: str | Unset = UNSET,
        channel_ids: builtins.list[str] | Unset = UNSET,
        day_of_week: DayOfWeek | str | None | Unset = UNSET,
        day_of_month: int | None | Unset = UNSET,
        week_of_month: None | Unset | WeekOfMonth | str = UNSET,
        blocks: Sequence[ReportScheduleBlockRequest | Mapping[str, Any]]
        | Unset = UNSET,
        is_enabled: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ReportSchedule:
        """Update report schedule.

        Changes the fields the body names and returns the schedule as stored. A field left out keeps its
        value, an empty blocks returns to the standard message, null is taken for a day the schedule does not
        have, and it is refused for every other field. isEnabled pauses or resumes it, in one write with the
        other fields. What it delivers cannot change, and a dashboard's schedule refuses blocks with 400.
        Needs a token with `manageReportSchedules` on the workspace for every request, and
        `viewSavingsFindings` too for a savings block, over the view its savingsViewId names, and to change
        the channels of a schedule that has one or whose dashboard shows a savings view.

        It sends `PATCH /v1/report-schedules/{reportScheduleId}`.

        Args:
            report_schedule_id: The report schedule's ID.
            name: The report schedule's name. Left out, it stays as it is. At most 200 characters.
            frequency: How often it is sent: `daily`, `weekdays` (Monday to Friday), `weekly`, `monthly`, or
                `onDemand` for only when someone asks. Left out, it stays as it is.
            delivery_hour: The hour of the day it is sent at, in `time_zone`. Left out, it stays as it is.
                From 0 to 23.
            time_zone: The IANA time zone the schedule runs in, such as `Europe/Berlin`. Left out, it stays as
                it is.
            channel_ids: The email, Slack or Teams notification channels it is sent to. Left out, they stay as
                they are. 1 to 20.
            day_of_week: The weekday a `weekly` schedule is sent on, or a `monthly` one together with
                `week_of_month`. Null is taken only for a schedule that has no weekday. Left out, it stays as
                it is.
            day_of_month: The day of the month a `monthly` schedule is sent on, in place of a week of the
                month. Null is taken only for a schedule that has no day of the month. Left out, it stays as
                it is. From 1 to 28.
            week_of_month: The week of the month a `monthly` schedule is sent in, on `day_of_week`: `first`,
                `second`, `third`, `fourth` or `last`. It takes the place of a day of the month. Null is taken
                only for a schedule that has no week of the month. Left out, it stays as it is.
            blocks: The message's sections, in order. An empty list returns to the standard message. Left out,
                they stay as they are. A dashboard takes none. At most 10, of which at most 3 are `changes`.
            is_enabled: Whether the report schedule is on. While it is off, no delivery is planned. Left out,
                it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(report_schedule_id,),
            json=UpdateReportScheduleRequest(
                name=name,
                frequency=frequency,
                delivery_hour=delivery_hour,
                time_zone=time_zone,
                channel_ids=channel_ids,
                day_of_week=day_of_week,
                day_of_month=day_of_month,
                week_of_month=week_of_month,
                blocks=as_list(blocks),
                is_enabled=is_enabled,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
