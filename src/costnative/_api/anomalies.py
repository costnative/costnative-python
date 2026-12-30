"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day
from ..models.anomaly import Anomaly
from ..models.anomaly_page import AnomalyPage
from ..models.anomaly_severity import AnomalySeverity
from ..models.anomaly_status import AnomalyStatus
from ..models.update_anomaly_request import UpdateAnomalyRequest
from ..types import UNSET, Unset

_GET: Operation[Anomaly] = Operation(
    "anomalies.get",
    "GET",
    "/v1/anomalies/{anomalyId}",
    {200: Anomaly.from_dict},
    versioned=True,
)
_LIST: Operation[AnomalyPage] = Operation(
    "anomalies.list",
    "GET",
    "/v1/anomalies",
    {200: AnomalyPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[Anomaly] = Operation(
    "anomalies.update",
    "PATCH",
    "/v1/anomalies/{anomalyId}",
    {200: Anomaly.from_dict},
    versioned=True,
)


class AnomaliesResource(Resource):
    """The operations of ``client.anomalies``."""

    def get(
        self,
        anomaly_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Anomaly:
        """Get anomaly.

        Returns one detected cost anomaly as the list of anomalies answers it. An anomaly the token may not
        read answers 404, as one that does not exist does. Needs a token with `viewAnomalies`; a workspace
        token reads one of its own workspace only.

        It sends `GET /v1/anomalies/{anomalyId}`.

        Args:
            anomaly_id: The anomaly's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(anomaly_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        severities: builtins.list[AnomalySeverity | str] | None | Unset = UNSET,
        statuses: builtins.list[AnomalyStatus | str] | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Anomaly, AnomalyPage]:
        """List anomalies.

        Returns detected cost anomalies, newest charge date first. With workspaceId, only that workspace's; an
        unknown workspaceId, or one of connectionIds not linked to it, answers 404, and a workspace the token
        may not view anomalies in answers 403. An unknown ID in connectionIds answers 404. Needs a token with
        `viewAnomalies`; a workspace token lists its own workspace only.

        It sends `GET /v1/anomalies`.

        Args:
            workspace_id: Only the anomalies of this workspace. Left out, it is the client's `workspace_id`,
                and without one those of every workspace the token can view.
            connection_ids: Only the anomalies in the cost of these connections. Repeat the parameter for
                several. Left out, those in the cost of every connection. At most 100. At most 100 values.
            severities: Only the anomalies of one of these severities: `low`, `medium`, `high` or `critical`.
                Repeat the parameter for several. Left out, those of every severity. At most 4 values.
            statuses: Only the anomalies in one of these statuses: `open`, `acknowledged`, `archived` or
                `ignored`. Repeat the parameter for several. Left out, those in every status. At most 4
                values.
            start_date: Only the anomalies whose `anomalyDate` is this day or later.
            end_date: Only the anomalies whose `anomalyDate` is this day or earlier. Not before `start_date`.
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
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "connectionIds": connection_ids,
                    "severities": severities,
                    "statuses": statuses,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        anomaly_id: str,
        *,
        status: AnomalyStatus | str | Unset = UNSET,
        ignore_reason: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Anomaly:
        """Update anomaly.

        Sets the status of an anomaly, whatever it is now: acknowledges, archives, ignores or reopens it, and
        answers it as it is then. Setting a status clears the `status_reason` of an anomaly Costnative
        archived, and acknowledging an acknowledged one sets a new `acknowledged_at`. Detection no longer
        changes the status afterwards. A body without a status changes nothing. Needs a token with
        `acknowledgeAnomaly` on the workspace.

        It sends `PATCH /v1/anomalies/{anomalyId}`.

        Args:
            anomaly_id: The anomaly's ID.
            status: Where the anomaly stands: `open`, `acknowledged`, `archived` or `ignored`, from any other
                of them. Once it is set, Costnative no longer archives the anomaly by itself. Left out, it
                stays as it is.
            ignore_reason: Why the anomaly is ignored, in your own words. Required with the status `ignored`
                and refused without it. Spaces around it are dropped, and it cannot be blank. At most 500
                characters.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(anomaly_id,),
            json=UpdateAnomalyRequest(
                status=status, ignore_reason=ignore_reason
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncAnomaliesResource(AsyncResource):
    """The operations of ``client.anomalies``."""

    async def get(
        self,
        anomaly_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Anomaly:
        """Get anomaly.

        Returns one detected cost anomaly as the list of anomalies answers it. An anomaly the token may not
        read answers 404, as one that does not exist does. Needs a token with `viewAnomalies`; a workspace
        token reads one of its own workspace only.

        It sends `GET /v1/anomalies/{anomalyId}`.

        Args:
            anomaly_id: The anomaly's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(anomaly_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        severities: builtins.list[AnomalySeverity | str] | None | Unset = UNSET,
        statuses: builtins.list[AnomalyStatus | str] | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Anomaly, AnomalyPage]:
        """List anomalies.

        Returns detected cost anomalies, newest charge date first. With workspaceId, only that workspace's; an
        unknown workspaceId, or one of connectionIds not linked to it, answers 404, and a workspace the token
        may not view anomalies in answers 403. An unknown ID in connectionIds answers 404. Needs a token with
        `viewAnomalies`; a workspace token lists its own workspace only.

        It sends `GET /v1/anomalies`.

        Args:
            workspace_id: Only the anomalies of this workspace. Left out, it is the client's `workspace_id`,
                and without one those of every workspace the token can view.
            connection_ids: Only the anomalies in the cost of these connections. Repeat the parameter for
                several. Left out, those in the cost of every connection. At most 100. At most 100 values.
            severities: Only the anomalies of one of these severities: `low`, `medium`, `high` or `critical`.
                Repeat the parameter for several. Left out, those of every severity. At most 4 values.
            statuses: Only the anomalies in one of these statuses: `open`, `acknowledged`, `archived` or
                `ignored`. Repeat the parameter for several. Left out, those in every status. At most 4
                values.
            start_date: Only the anomalies whose `anomalyDate` is this day or later.
            end_date: Only the anomalies whose `anomalyDate` is this day or earlier. Not before `start_date`.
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
                    "workspaceId": self._client._default_workspace(workspace_id),
                    "connectionIds": connection_ids,
                    "severities": severities,
                    "statuses": statuses,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        anomaly_id: str,
        *,
        status: AnomalyStatus | str | Unset = UNSET,
        ignore_reason: None | str | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Anomaly:
        """Update anomaly.

        Sets the status of an anomaly, whatever it is now: acknowledges, archives, ignores or reopens it, and
        answers it as it is then. Setting a status clears the `status_reason` of an anomaly Costnative
        archived, and acknowledging an acknowledged one sets a new `acknowledged_at`. Detection no longer
        changes the status afterwards. A body without a status changes nothing. Needs a token with
        `acknowledgeAnomaly` on the workspace.

        It sends `PATCH /v1/anomalies/{anomalyId}`.

        Args:
            anomaly_id: The anomaly's ID.
            status: Where the anomaly stands: `open`, `acknowledged`, `archived` or `ignored`, from any other
                of them. Once it is set, Costnative no longer archives the anomaly by itself. Left out, it
                stays as it is.
            ignore_reason: Why the anomaly is ignored, in your own words. Required with the status `ignored`
                and refused without it. Spaces around it are dropped, and it cannot be blank. At most 500
                characters.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(anomaly_id,),
            json=UpdateAnomalyRequest(
                status=status, ignore_reason=ignore_reason
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
