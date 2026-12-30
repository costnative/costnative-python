"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from .._values import sent_day
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.kubernetes_efficiency import KubernetesEfficiency
from ..models.kubernetes_efficiency_history import KubernetesEfficiencyHistory
from ..types import UNSET, Unset

_GET_EFFICIENCY: Operation[KubernetesEfficiency] = Operation(
    "kubernetes.get_efficiency",
    "GET",
    "/v1/kubernetes/efficiency",
    {200: KubernetesEfficiency.from_dict},
)
_GET_EFFICIENCY_HISTORY: Operation[KubernetesEfficiencyHistory] = Operation(
    "kubernetes.get_efficiency_history",
    "GET",
    "/v1/kubernetes/efficiency/history",
    {200: KubernetesEfficiencyHistory.from_dict},
)


class KubernetesResource(Resource):
    """The operations of ``client.kubernetes``."""

    def get_efficiency(
        self,
        *,
        group_by: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> KubernetesEfficiency:
        """Get Kubernetes efficiency.

        Returns, without the cost of volumes, the cost, idle cost, unused request cost and CPU and memory used
        and peak over requested of the workspace's Kubernetes clusters over a window, per cluster, namespace,
        workload, node pool, region or value of a pod or node label, largest cost first. It reads the
        clusters' own rows, never the cloud connection's, and returns at most 500 rows; total adds up every
        row, those left out included. Needs a token with `viewCosts` on the workspace. It also needs
        `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/kubernetes/efficiency`.

        Args:
            group_by: What each row is, written as `group_by` on `GET /v1/costs` writes a slot: cluster,
                namespace, workload, region, nodePool or label:<key>, with the key of a pod label
                (k8s:label:<name>) or a node label (k8s:node_label:<name>). A workload is a controller, or a
                pod without one, and a node pool is of one cluster. A region or a label's value goes across
                clusters.
            workspace_id: The workspace whose clusters are read. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_EFFICIENCY,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "groupBy": group_by,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def get_efficiency_history(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> KubernetesEfficiencyHistory:
        """Get Kubernetes efficiency over time.

        Returns, without the cost of volumes, the cost, idle cost, unused request cost and CPU and memory used
        and peak over requested of the workspace's Kubernetes clusters together, one point per day, week,
        month or quarter, oldest first. A bin without a report from any cluster has no point. The points of a
        window add up to the total of GET /v1/kubernetes/efficiency over the same window and filter. Needs a
        token with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `GET /v1/kubernetes/efficiency/history`.

        Args:
            workspace_id: The workspace whose clusters are read. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            granularity: The bin each point covers: `day`, `week` (from Monday), `month` or `quarter`. The
                agent reports by the day, so `hour` and `cumulative` are refused.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_EFFICIENCY_HISTORY,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "granularity": granularity,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
            },
            timeout=timeout,
            response_info=response_info,
        )


class AsyncKubernetesResource(AsyncResource):
    """The operations of ``client.kubernetes``."""

    async def get_efficiency(
        self,
        *,
        group_by: str,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> KubernetesEfficiency:
        """Get Kubernetes efficiency.

        Returns, without the cost of volumes, the cost, idle cost, unused request cost and CPU and memory used
        and peak over requested of the workspace's Kubernetes clusters over a window, per cluster, namespace,
        workload, node pool, region or value of a pod or node label, largest cost first. It reads the
        clusters' own rows, never the cloud connection's, and returns at most 500 rows; total adds up every
        row, those left out included. Needs a token with `viewCosts` on the workspace. It also needs
        `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/kubernetes/efficiency`.

        Args:
            group_by: What each row is, written as `group_by` on `GET /v1/costs` writes a slot: cluster,
                namespace, workload, region, nodePool or label:<key>, with the key of a pod label
                (k8s:label:<name>) or a node label (k8s:node_label:<name>). A workload is a controller, or a
                pod without one, and a node pool is of one cluster. A region or a label's value goes across
                clusters.
            workspace_id: The workspace whose clusters are read. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_EFFICIENCY,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "groupBy": group_by,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def get_efficiency_history(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> KubernetesEfficiencyHistory:
        """Get Kubernetes efficiency over time.

        Returns, without the cost of volumes, the cost, idle cost, unused request cost and CPU and memory used
        and peak over requested of the workspace's Kubernetes clusters together, one point per day, week,
        month or quarter, oldest first. A bin without a report from any cluster has no point. The points of a
        window add up to the total of GET /v1/kubernetes/efficiency over the same window and filter. Needs a
        token with `viewCosts` on the workspace. It also needs `viewCostReports` to read cost through a saved
        filter.

        It sends `GET /v1/kubernetes/efficiency/history`.

        Args:
            workspace_id: The workspace whose clusters are read. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            granularity: The bin each point covers: `day`, `week` (from Monday), `month` or `quarter`. The
                agent reports by the day, so `hour` and `cumulative` are refused.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_EFFICIENCY_HISTORY,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "granularity": granularity,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
            },
            timeout=timeout,
            response_info=response_info,
        )
