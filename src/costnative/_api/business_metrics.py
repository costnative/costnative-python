"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list, sent_day
from ..models.business_metric import BusinessMetric
from ..models.business_metric_import import BusinessMetricImport
from ..models.business_metric_page import BusinessMetricPage
from ..models.business_metric_source import BusinessMetricSource
from ..models.business_metric_source_query_request import (
    BusinessMetricSourceQueryRequest,
)
from ..models.business_metric_source_type import BusinessMetricSourceType
from ..models.business_metric_value import BusinessMetricValue
from ..models.business_metric_value_page import BusinessMetricValuePage
from ..models.business_metric_value_request import BusinessMetricValueRequest
from ..models.business_metric_values_deleted import BusinessMetricValuesDeleted
from ..models.create_business_metric_request import CreateBusinessMetricRequest
from ..models.import_business_metric_values_request import (
    ImportBusinessMetricValuesRequest,
)
from ..models.metric_gap_fill import MetricGapFill
from ..models.metric_granularity import MetricGranularity
from ..models.metric_roll_up import MetricRollUp
from ..models.set_business_metric_source_request import SetBusinessMetricSourceRequest
from ..models.update_business_metric_request import UpdateBusinessMetricRequest
from ..types import UNSET, Unset

_CREATE: Operation[BusinessMetric] = Operation(
    "business_metrics.create",
    "POST",
    "/v1/business-metrics",
    {201: BusinessMetric.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "business_metrics.delete", "DELETE", "/v1/business-metrics/{businessMetricId}", {}
)
_DELETE_VALUES: Operation[BusinessMetricValuesDeleted] = Operation(
    "business_metrics.delete_values",
    "DELETE",
    "/v1/business-metrics/{businessMetricId}/values",
    {200: BusinessMetricValuesDeleted.from_dict},
)
_GET: Operation[BusinessMetric] = Operation(
    "business_metrics.get",
    "GET",
    "/v1/business-metrics/{businessMetricId}",
    {200: BusinessMetric.from_dict},
    versioned=True,
)
_IMPORT_VALUES: Operation[BusinessMetricImport] = Operation(
    "business_metrics.import_values",
    "POST",
    "/v1/business-metrics/{businessMetricId}/values",
    {200: BusinessMetricImport.from_dict},
)
_LIST: Operation[BusinessMetricPage] = Operation(
    "business_metrics.list",
    "GET",
    "/v1/business-metrics",
    {200: BusinessMetricPage.from_dict},
    largest_page=100,
)
_LIST_VALUES: Operation[BusinessMetricValuePage] = Operation(
    "business_metrics.list_values",
    "GET",
    "/v1/business-metrics/{businessMetricId}/values",
    {200: BusinessMetricValuePage.from_dict},
    largest_page=1000,
)
_REMOVE_SOURCE: Operation[None] = Operation(
    "business_metrics.remove_source",
    "DELETE",
    "/v1/business-metrics/{businessMetricId}/source",
    {},
)
_SET_SOURCE: Operation[BusinessMetricSource] = Operation(
    "business_metrics.set_source",
    "PUT",
    "/v1/business-metrics/{businessMetricId}/source",
    {200: BusinessMetricSource.from_dict, 201: BusinessMetricSource.from_dict},
)
_UPDATE: Operation[BusinessMetric] = Operation(
    "business_metrics.update",
    "PATCH",
    "/v1/business-metrics/{businessMetricId}",
    {200: BusinessMetric.from_dict},
    versioned=True,
)


class BusinessMetricsResource(Resource):
    """The operations of ``client.business_metrics``."""

    def create(
        self,
        *,
        name: str,
        unit: str,
        workspace_id: str | Unset = UNSET,
        label_columns: builtins.list[str] | None | Unset = UNSET,
        roll_up: MetricRollUp | str | Unset = UNSET,
        gap_fill: MetricGapFill | str | Unset = UNSET,
        granularity: MetricGranularity | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Create business metric.

        Creates a business metric whose values, by the day or by the UTC hour, a cost report divides cost by.
        A workspace holds a bounded number of metrics: past it, the request is refused with 422
        limit_exceeded. Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/business-metrics`.

        Args:
            name: The business metric's name. Spaces around it are removed. From 1 to 200 characters.
            unit: What the metric counts, in the singular, such as `customer` or `transaction`. Spaces around
                it are removed. From 1 to 50 characters.
            workspace_id: The workspace to create the business metric in. Left out, it is the client's
                `workspace_id`.
            label_columns: The labels each value can carry, such as `customer` or `region`. They cannot change
                later. Spaces around them are removed, they differ by more than case, and none is `date`,
                `amount` or, for a metric by the hour, `hour`. Left out, there are none. At most 5, each of at
                most 100 characters.
            roll_up: How days add up to a longer period in a cost report: `sum` for a volume such as
                transactions, or `average`, `maximum`, `minimum` or `last` for a count such as active users.
                Left out, it is `sum`.
            gap_fill: What a day without a value counts as: `none`, `zero`, or `carryForward` for the last
                value of the 92 days before, which `sum` refuses. Left out, it is `none`.
            granularity: What each value is for: a `day`, or an `hour` in UTC, which lets a cost report by the
                hour use the metric. It cannot change later. Left out, it is `day`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateBusinessMetricRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                unit=unit,
                label_columns=label_columns,
                roll_up=roll_up,
                gap_fill=gap_fill,
                granularity=granularity,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        business_metric_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete business metric.

        Deletes a business metric and its values. A report charting its unit cost goes back to cost alone.
        Refused with 409 while a shared segment splits its cost by the metric. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(business_metric_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def delete_values(
        self,
        business_metric_id: str,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricValuesDeleted:
        """Delete business metric values.

        Deletes every value of a business metric from startDate through endDate, both included and both
        required, and answers how many daily values went. A metric by the hour loses the UTC hours of those
        days with them. Deleted values are gone: a report reads those days as the metric's gap fill says. A
        metric that a source fills, a connection or the workspace's AI usage, keeps its values: 409. Needs a
        token with `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            start_date: The first day deleted, included. Required, so a left-out bound never deletes
                everything.
            end_date: The last day deleted, included. Required, so a left-out bound never deletes everything.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE_VALUES,
            ids=(business_metric_id,),
            query={
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        business_metric_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Get business metric.

        Returns one business metric. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(business_metric_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def import_values(
        self,
        business_metric_id: str,
        *,
        values: Sequence[BusinessMetricValueRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricImport:
        """Import business metric values.

        Stores dated values, each replacing the amount the metric holds for its day and labels, so a repeated
        request changes nothing. A metric by the hour takes the UTC hour of each value and rolls each day up
        from its hours; it keeps the days for good and the hours for 62 days, so an hour of a day whose hours
        are gone is refused whole with 422 business_rule_violation. An organization stores a bounded number of
        values across all its metrics: a request that would add past it is refused whole with 422
        limit_exceeded, and one that only replaces stored values always passes. A metric that a source fills,
        a connection or the workspace's AI usage, takes no import: 409. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            values: The values to store. Each takes the place of the one the metric has for the same day or
                hour and the same labels, so sending them again changes nothing. The same day or hour with the
                same labels twice is refused, and one refused value refuses them all. From 1 to 10,000.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _IMPORT_VALUES,
            ids=(business_metric_id,),
            json=ImportBusinessMetricValuesRequest(values=as_list(values)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[BusinessMetric, BusinessMetricPage]:
        """List business metrics.

        Returns a workspace's business metrics, by name. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/business-metrics`.

        Args:
            workspace_id: The workspace whose business metrics are listed. Left out, it is the client's
                `workspace_id`.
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
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_values(
        self,
        business_metric_id: str,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: MetricGranularity | str | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[BusinessMetricValue, BusinessMetricValuePage]:
        """List business metric values.

        Returns a business metric's values between two days, both included, by day, or by hour for a metric
        kept by the hour, earliest first and then by labels. `hour` is refused with 400 for a metric by the
        day. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            start_date: The first day listed, included. Omitted, the listing starts at the earliest value.
            end_date: The last day listed, included. Omitted, the listing ends at the latest value.
            granularity: `hour` lists an hourly metric's UTC hours on those days, by hour; `day`, the default,
                lists its days.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 1000. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_VALUES,
                {
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "granularity": granularity,
                    "page": page,
                    "limit": limit,
                },
                (business_metric_id,),
                timeout,
            ),
        )

    def remove_source(
        self,
        business_metric_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove business metric source.

        Stops filling a business metric from its connection or the workspace's AI usage. Its values stay, and
        imports are accepted again. A metric with no source answers 204 too. Needs a token with
        `manageBusinessMetrics` on the workspace. It also needs an organization token with `manageConnections`
        to remove a source that reads a connection.

        It sends `DELETE /v1/business-metrics/{businessMetricId}/source`.

        Args:
            business_metric_id: The business metric's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _REMOVE_SOURCE,
            ids=(business_metric_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def set_source(
        self,
        business_metric_id: str,
        *,
        type_: BusinessMetricSourceType | str,
        query: BusinessMetricSourceQueryRequest | Mapping[str, Any],
        connection_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricSource:
        """Set business metric source.

        Fills a business metric every day, in place of any source it has: from one of the organization's
        connections or from the AI usage the workspace's own tools report, as type says. Before anything is
        saved, the source's last seven closed days are read to check the query, which can take up to 90
        seconds for a connection; nothing is stored by the check. A provider that does not answer it in that
        time is answered 503, and nothing is saved. A saved source reads the metric's history from the start
        and then every day, and the metric takes no import while it stands. Sending the query the metric
        already reads answers the stored source and reads nothing. Each check of a connection is one of the 30
        connection checks an organization runs an hour, which credential tests share, so a client that repeats
        a request answered 503 spends one more. 201 when the metric had no source, 200 when it had one. Needs
        a token with `manageBusinessMetrics` on the workspace to set a source, and `viewCosts` too where it is
        the workspace's AI usage. It also needs an organization token with `manageConnections` to read a
        connection, or to replace a source that reads one.

        It sends `PUT /v1/business-metrics/{businessMetricId}/source`.

        Args:
            business_metric_id: The business metric's ID.
            type_: What fills the metric: `connection`, one of the organization's connections, or `aiUsage`,
                the AI usage the workspace's own tools report.
            query: What to read, under the name of the source it is for: the connection's `provider`, such as
                `metronome`, or `aiUsage`. It is stored in a normal form, with the fields left out filled in.
                At most 4,000 characters.
            connection_id: The connection to fill the metric from, of a provider that can fill a business
                metric. Required with the type `connection` and refused with `aiUsage`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SET_SOURCE,
            ids=(business_metric_id,),
            json=SetBusinessMetricSourceRequest(
                type_=type_, query=query, connection_id=connection_id
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def update(
        self,
        business_metric_id: str,
        *,
        name: str | Unset = UNSET,
        unit: str | Unset = UNSET,
        roll_up: MetricRollUp | str | Unset = UNSET,
        gap_fill: MetricGapFill | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Update business metric.

        Changes the fields the body names, and a field left out keeps its value. A metric always has each of
        them, so null is refused. Its label columns and its granularity stay as they were created. The unit
        stays too while a shared segment measures its cost in it: 409. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `PATCH /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            name: The business metric's name. Spaces around it are removed. Left out, it stays as it is. From
                1 to 200 characters.
            unit: What the metric counts, in the singular, such as `customer`. It cannot change while a shared
                segment splits its cost by the metric. Spaces around it are removed. Left out, it stays as it
                is. From 1 to 50 characters.
            roll_up: How days add up to a longer period in a cost report: `sum`, `average`, `maximum`,
                `minimum` or `last`. Left out, it stays as it is.
            gap_fill: What a day without a value counts as: `none`, `zero`, or `carryForward` for the last
                value of the 92 days before, which `sum` refuses. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(business_metric_id,),
            json=UpdateBusinessMetricRequest(
                name=name, unit=unit, roll_up=roll_up, gap_fill=gap_fill
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncBusinessMetricsResource(AsyncResource):
    """The operations of ``client.business_metrics``."""

    async def create(
        self,
        *,
        name: str,
        unit: str,
        workspace_id: str | Unset = UNSET,
        label_columns: builtins.list[str] | None | Unset = UNSET,
        roll_up: MetricRollUp | str | Unset = UNSET,
        gap_fill: MetricGapFill | str | Unset = UNSET,
        granularity: MetricGranularity | str | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Create business metric.

        Creates a business metric whose values, by the day or by the UTC hour, a cost report divides cost by.
        A workspace holds a bounded number of metrics: past it, the request is refused with 422
        limit_exceeded. Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/business-metrics`.

        Args:
            name: The business metric's name. Spaces around it are removed. From 1 to 200 characters.
            unit: What the metric counts, in the singular, such as `customer` or `transaction`. Spaces around
                it are removed. From 1 to 50 characters.
            workspace_id: The workspace to create the business metric in. Left out, it is the client's
                `workspace_id`.
            label_columns: The labels each value can carry, such as `customer` or `region`. They cannot change
                later. Spaces around them are removed, they differ by more than case, and none is `date`,
                `amount` or, for a metric by the hour, `hour`. Left out, there are none. At most 5, each of at
                most 100 characters.
            roll_up: How days add up to a longer period in a cost report: `sum` for a volume such as
                transactions, or `average`, `maximum`, `minimum` or `last` for a count such as active users.
                Left out, it is `sum`.
            gap_fill: What a day without a value counts as: `none`, `zero`, or `carryForward` for the last
                value of the 92 days before, which `sum` refuses. Left out, it is `none`.
            granularity: What each value is for: a `day`, or an `hour` in UTC, which lets a cost report by the
                hour use the metric. It cannot change later. Left out, it is `day`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateBusinessMetricRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                unit=unit,
                label_columns=label_columns,
                roll_up=roll_up,
                gap_fill=gap_fill,
                granularity=granularity,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        business_metric_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete business metric.

        Deletes a business metric and its values. A report charting its unit cost goes back to cost alone.
        Refused with 409 while a shared segment splits its cost by the metric. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(business_metric_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete_values(
        self,
        business_metric_id: str,
        *,
        start_date: datetime.date,
        end_date: datetime.date,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricValuesDeleted:
        """Delete business metric values.

        Deletes every value of a business metric from startDate through endDate, both included and both
        required, and answers how many daily values went. A metric by the hour loses the UTC hours of those
        days with them. Deleted values are gone: a report reads those days as the metric's gap fill says. A
        metric that a source fills, a connection or the workspace's AI usage, keeps its values: 409. Needs a
        token with `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            start_date: The first day deleted, included. Required, so a left-out bound never deletes
                everything.
            end_date: The last day deleted, included. Required, so a left-out bound never deletes everything.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE_VALUES,
            ids=(business_metric_id,),
            query={
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        business_metric_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Get business metric.

        Returns one business metric. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(business_metric_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def import_values(
        self,
        business_metric_id: str,
        *,
        values: Sequence[BusinessMetricValueRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricImport:
        """Import business metric values.

        Stores dated values, each replacing the amount the metric holds for its day and labels, so a repeated
        request changes nothing. A metric by the hour takes the UTC hour of each value and rolls each day up
        from its hours; it keeps the days for good and the hours for 62 days, so an hour of a day whose hours
        are gone is refused whole with 422 business_rule_violation. An organization stores a bounded number of
        values across all its metrics: a request that would add past it is refused whole with 422
        limit_exceeded, and one that only replaces stored values always passes. A metric that a source fills,
        a connection or the workspace's AI usage, takes no import: 409. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            values: The values to store. Each takes the place of the one the metric has for the same day or
                hour and the same labels, so sending them again changes nothing. The same day or hour with the
                same labels twice is refused, and one refused value refuses them all. From 1 to 10,000.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _IMPORT_VALUES,
            ids=(business_metric_id,),
            json=ImportBusinessMetricValuesRequest(values=as_list(values)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[BusinessMetric, BusinessMetricPage]:
        """List business metrics.

        Returns a workspace's business metrics, by name. Needs a token with `viewCostReports` on the
        workspace.

        It sends `GET /v1/business-metrics`.

        Args:
            workspace_id: The workspace whose business metrics are listed. Left out, it is the client's
                `workspace_id`.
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
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_values(
        self,
        business_metric_id: str,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: MetricGranularity | str | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[BusinessMetricValue, BusinessMetricValuePage]:
        """List business metric values.

        Returns a business metric's values between two days, both included, by day, or by hour for a metric
        kept by the hour, earliest first and then by labels. `hour` is refused with 400 for a metric by the
        day. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/business-metrics/{businessMetricId}/values`.

        Args:
            business_metric_id: The business metric's ID.
            start_date: The first day listed, included. Omitted, the listing starts at the earliest value.
            end_date: The last day listed, included. Omitted, the listing ends at the latest value.
            granularity: `hour` lists an hourly metric's UTC hours on those days, by hour; `day`, the default,
                lists its days.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 1000. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_VALUES,
                {
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "granularity": granularity,
                    "page": page,
                    "limit": limit,
                },
                (business_metric_id,),
                timeout,
            ),
        )

    async def remove_source(
        self,
        business_metric_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Remove business metric source.

        Stops filling a business metric from its connection or the workspace's AI usage. Its values stay, and
        imports are accepted again. A metric with no source answers 204 too. Needs a token with
        `manageBusinessMetrics` on the workspace. It also needs an organization token with `manageConnections`
        to remove a source that reads a connection.

        It sends `DELETE /v1/business-metrics/{businessMetricId}/source`.

        Args:
            business_metric_id: The business metric's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _REMOVE_SOURCE,
            ids=(business_metric_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def set_source(
        self,
        business_metric_id: str,
        *,
        type_: BusinessMetricSourceType | str,
        query: BusinessMetricSourceQueryRequest | Mapping[str, Any],
        connection_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetricSource:
        """Set business metric source.

        Fills a business metric every day, in place of any source it has: from one of the organization's
        connections or from the AI usage the workspace's own tools report, as type says. Before anything is
        saved, the source's last seven closed days are read to check the query, which can take up to 90
        seconds for a connection; nothing is stored by the check. A provider that does not answer it in that
        time is answered 503, and nothing is saved. A saved source reads the metric's history from the start
        and then every day, and the metric takes no import while it stands. Sending the query the metric
        already reads answers the stored source and reads nothing. Each check of a connection is one of the 30
        connection checks an organization runs an hour, which credential tests share, so a client that repeats
        a request answered 503 spends one more. 201 when the metric had no source, 200 when it had one. Needs
        a token with `manageBusinessMetrics` on the workspace to set a source, and `viewCosts` too where it is
        the workspace's AI usage. It also needs an organization token with `manageConnections` to read a
        connection, or to replace a source that reads one.

        It sends `PUT /v1/business-metrics/{businessMetricId}/source`.

        Args:
            business_metric_id: The business metric's ID.
            type_: What fills the metric: `connection`, one of the organization's connections, or `aiUsage`,
                the AI usage the workspace's own tools report.
            query: What to read, under the name of the source it is for: the connection's `provider`, such as
                `metronome`, or `aiUsage`. It is stored in a normal form, with the fields left out filled in.
                At most 4,000 characters.
            connection_id: The connection to fill the metric from, of a provider that can fill a business
                metric. Required with the type `connection` and refused with `aiUsage`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SET_SOURCE,
            ids=(business_metric_id,),
            json=SetBusinessMetricSourceRequest(
                type_=type_, query=query, connection_id=connection_id
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def update(
        self,
        business_metric_id: str,
        *,
        name: str | Unset = UNSET,
        unit: str | Unset = UNSET,
        roll_up: MetricRollUp | str | Unset = UNSET,
        gap_fill: MetricGapFill | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> BusinessMetric:
        """Update business metric.

        Changes the fields the body names, and a field left out keeps its value. A metric always has each of
        them, so null is refused. Its label columns and its granularity stay as they were created. The unit
        stays too while a shared segment measures its cost in it: 409. Needs a token with
        `manageBusinessMetrics` on the workspace.

        It sends `PATCH /v1/business-metrics/{businessMetricId}`.

        Args:
            business_metric_id: The business metric's ID.
            name: The business metric's name. Spaces around it are removed. Left out, it stays as it is. From
                1 to 200 characters.
            unit: What the metric counts, in the singular, such as `customer`. It cannot change while a shared
                segment splits its cost by the metric. Spaces around it are removed. Left out, it stays as it
                is. From 1 to 50 characters.
            roll_up: How days add up to a longer period in a cost report: `sum`, `average`, `maximum`,
                `minimum` or `last`. Left out, it stays as it is.
            gap_fill: What a day without a value counts as: `none`, `zero`, or `carryForward` for the last
                value of the 92 days before, which `sum` refuses. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(business_metric_id,),
            json=UpdateBusinessMetricRequest(
                name=name, unit=unit, roll_up=roll_up, gap_fill=gap_fill
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
