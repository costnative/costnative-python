"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day
from ..models.big_query_job_detail import BigQueryJobDetail
from ..models.big_query_job_page import BigQueryJobPage
from ..models.big_query_job_row import BigQueryJobRow
from ..models.big_query_job_sort import BigQueryJobSort
from ..models.date_range import DateRange
from ..types import UNSET, Unset

_GET_JOB: Operation[BigQueryJobDetail] = Operation(
    "bigquery.get_job",
    "GET",
    "/v1/bigquery/jobs/{jobId}",
    {200: BigQueryJobDetail.from_dict},
)
_LIST_JOBS: Operation[BigQueryJobPage] = Operation(
    "bigquery.list_jobs",
    "GET",
    "/v1/bigquery/jobs",
    {200: BigQueryJobPage.from_dict},
    largest_page=100,
)


class BigqueryResource(Resource):
    """The operations of ``client.bigquery``."""

    def get_job(
        self,
        job_id: str,
        *,
        project_id: str,
        location: str,
        workspace_id: str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BigQueryJobDetail:
        """Get BigQuery job.

        Returns one finished query job with what it cost and, only where its connection turned statements on,
        its statement, the tables it read and its stages, read from Google for this request and neither stored
        nor logged. A job not kept for a project the workspace reads answers 404. Needs a token with
        `viewCosts` on the workspace.

        It sends `GET /v1/bigquery/jobs/{jobId}`.

        Args:
            job_id: The job's ID.
            project_id: The project the job ran in. A job id is unique only within a project and location.
            location: The location the job ran in, as the list names it, such as `US`.
            workspace_id: The workspace that reads the job's project. Left out, it is the client's
                `workspace_id`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_JOB,
            ids=(job_id,),
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "projectId": project_id,
                "location": location,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list_jobs(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        group_by: None | str | Unset = UNSET,
        sort: BigQueryJobSort | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[BigQueryJobRow, BigQueryJobPage]:
        """List BigQuery jobs.

        Returns the finished query jobs of the Google Cloud projects the workspace's connections name for
        their BigQuery jobs, with each job's share of the day's billed query cost and the slot-hours it used
        per tebibyte billed, job by job or grouped by a label. The rows are ordered by sort, highest first,
        and jobs that tie are newest first. It lists at most 500 rows over its pages, and meta totals every
        job, the failed or stopped ones, and the query cost no job explains. Needs a token with `viewCosts` on
        the workspace.

        It sends `GET /v1/bigquery/jobs`.

        Args:
            workspace_id: The workspace whose projects' jobs are listed. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`. The
                days are the UTC days the jobs were created on. Jobs are kept 35 days, so a window holds at
                most that many.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. The days are the UTC days the jobs were created on.
                Jobs are kept 35 days, so a window holds at most that many.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. The days
                are the UTC days the jobs were created on. Jobs are kept 35 days, so a window holds at most
                that many.
            group_by: Groups the jobs by the value of a label, one row per value: label:<key>, with a label
                key of at most 142 characters, such as `label:node_id` for dbt's. Left out, each row is one
                job.
            sort: What the rows are ordered by, highest first: their cost, or the slot-hours they used per
                tebibyte billed.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_JOBS,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "groupBy": group_by,
                    "sort": sort,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncBigqueryResource(AsyncResource):
    """The operations of ``client.bigquery``."""

    async def get_job(
        self,
        job_id: str,
        *,
        project_id: str,
        location: str,
        workspace_id: str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BigQueryJobDetail:
        """Get BigQuery job.

        Returns one finished query job with what it cost and, only where its connection turned statements on,
        its statement, the tables it read and its stages, read from Google for this request and neither stored
        nor logged. A job not kept for a project the workspace reads answers 404. Needs a token with
        `viewCosts` on the workspace.

        It sends `GET /v1/bigquery/jobs/{jobId}`.

        Args:
            job_id: The job's ID.
            project_id: The project the job ran in. A job id is unique only within a project and location.
            location: The location the job ran in, as the list names it, such as `US`.
            workspace_id: The workspace that reads the job's project. Left out, it is the client's
                `workspace_id`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_JOB,
            ids=(job_id,),
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "projectId": project_id,
                "location": location,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list_jobs(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        group_by: None | str | Unset = UNSET,
        sort: BigQueryJobSort | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[BigQueryJobRow, BigQueryJobPage]:
        """List BigQuery jobs.

        Returns the finished query jobs of the Google Cloud projects the workspace's connections name for
        their BigQuery jobs, with each job's share of the day's billed query cost and the slot-hours it used
        per tebibyte billed, job by job or grouped by a label. The rows are ordered by sort, highest first,
        and jobs that tie are newest first. It lists at most 500 rows over its pages, and meta totals every
        job, the failed or stopped ones, and the query cost no job explains. Needs a token with `viewCosts` on
        the workspace.

        It sends `GET /v1/bigquery/jobs`.

        Args:
            workspace_id: The workspace whose projects' jobs are listed. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`. The
                days are the UTC days the jobs were created on. Jobs are kept 35 days, so a window holds at
                most that many.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. The days are the UTC days the jobs were created on.
                Jobs are kept 35 days, so a window holds at most that many.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. The days
                are the UTC days the jobs were created on. Jobs are kept 35 days, so a window holds at most
                that many.
            group_by: Groups the jobs by the value of a label, one row per value: label:<key>, with a label
                key of at most 142 characters, such as `label:node_id` for dbt's. Left out, each row is one
                job.
            sort: What the rows are ordered by, highest first: their cost, or the slot-hours they used per
                tebibyte billed.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_JOBS,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "dateRange": date_range,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "groupBy": group_by,
                    "sort": sort,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
