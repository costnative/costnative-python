"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from .._values import sent_day
from ..models.allocation_coverage import AllocationCoverage
from ..models.cost_basis import CostBasis
from ..models.cost_line_trace import CostLineTrace
from ..models.date_range import DateRange
from ..models.trace_candidate_rule import TraceCandidateRule
from ..models.trace_cost_line_request import TraceCostLineRequest
from ..models.traced_cost_line import TracedCostLine
from ..types import UNSET, Unset

_GET_COVERAGE: Operation[AllocationCoverage] = Operation(
    "allocation.get_coverage",
    "GET",
    "/v1/allocation/coverage",
    {200: AllocationCoverage.from_dict},
)
_TRACE_COST_LINE: Operation[CostLineTrace] = Operation(
    "allocation.trace_cost_line",
    "POST",
    "/v1/allocation/trace",
    {200: CostLineTrace.from_dict},
)


class AllocationResource(Resource):
    """The operations of ``client.allocation``."""

    def get_coverage(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationCoverage:
        """Get allocation coverage.

        Answers the cost the saved rules allocate in the window, per currency and segment, on billed or
        effective cost, whichever `cost_basis` names or the workspace's reports default to. Needs a token with
        `viewCostAllocation` on the workspace.

        It sends `GET /v1/allocation/coverage`.

        Args:
            workspace_id: The workspace whose cost is allocated. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`. A
                window covers at most 366 days.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. A window covers at most 366 days.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. A window
                covers at most 366 days.
            cost_basis: Which cost is allocated: `billed`, or `effective`, which spreads a commitment's price
                over the usage it covers. `list` and `contracted` are refused, since cost is not allocated on
                them. Left out, it is the workspace's report default, or effective cost where that default is
                one of those two.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_COVERAGE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def trace_cost_line(
        self,
        *,
        cost_line: TracedCostLine | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        draft_virtual_tag_id: None | str | Unset = UNSET,
        candidate_rule: None | TraceCandidateRule | Mapping[str, Any] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostLineTrace:
        """Trace a cost line.

        What the workspace's virtual tags and allocation rules make of one cost line you type: each virtual
        tag's value and the tag key, rule or default that gave it, the rule and segment that claim the line,
        and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for a
        pool split by a business metric, the line's group and each segment's share of it or why it stays
        undistributed. With `draft_virtual_tag_id` it also traces the draft of that tag the console saved,
        which needs `manageTags`; with `candidate_rule` it says whether an unsaved rule would claim the line
        at its priority, which needs what the rule preview needs of its filter. It reads no cost but the
        quantity a split by measured usage needs, and writes nothing. 409 when `draft_virtual_tag_id` names a
        tag without a draft. Needs a token with `viewCostAllocation` on the workspace for every line,
        `manageTags` too to trace a tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved
        rule (candidateRule).

        It sends `POST /v1/allocation/trace`.

        Args:
            cost_line: The cost line to trace. A field left out of it counts as empty.
            workspace_id: The workspace whose virtual tags, lookup tables and allocation rules to trace the
                line through. Left out, it is the client's `workspace_id`.
            draft_virtual_tag_id: The virtual tag whose unpublished draft, which the console saves, to trace
                as well. It takes the right to edit virtual tags (`manageTags`). Left out, no draft is traced.
            candidate_rule: An allocation rule that is not saved, to see whether it would claim the line,
                which takes the right to read costs (`viewCosts`). Left out, none is tested.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _TRACE_COST_LINE,
            json=TraceCostLineRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                cost_line=cost_line,
                draft_virtual_tag_id=draft_virtual_tag_id,
                candidate_rule=candidate_rule,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncAllocationResource(AsyncResource):
    """The operations of ``client.allocation``."""

    async def get_coverage(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        cost_basis: CostBasis | str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AllocationCoverage:
        """Get allocation coverage.

        Answers the cost the saved rules allocate in the window, per currency and segment, on billed or
        effective cost, whichever `cost_basis` names or the workspace's reports default to. Needs a token with
        `viewCostAllocation` on the workspace.

        It sends `GET /v1/allocation/coverage`.

        Args:
            workspace_id: The workspace whose cost is allocated. Left out, it is the client's `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`. A
                window covers at most 366 days.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`. A window covers at most 366 days.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`. A window
                covers at most 366 days.
            cost_basis: Which cost is allocated: `billed`, or `effective`, which spreads a commitment's price
                over the usage it covers. `list` and `contracted` are refused, since cost is not allocated on
                them. Left out, it is the workspace's report default, or effective cost where that default is
                one of those two.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_COVERAGE,
            query={
                "workspaceId": self._client._needed_workspace(workspace_id),
                "dateRange": date_range,
                "startDate": sent_day("start_date", start_date),
                "endDate": sent_day("end_date", end_date),
                "costBasis": cost_basis,
            },
            timeout=timeout,
            response_info=response_info,
        )

    async def trace_cost_line(
        self,
        *,
        cost_line: TracedCostLine | Mapping[str, Any],
        workspace_id: str | Unset = UNSET,
        draft_virtual_tag_id: None | str | Unset = UNSET,
        candidate_rule: None | TraceCandidateRule | Mapping[str, Any] | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostLineTrace:
        """Trace a cost line.

        What the workspace's virtual tags and allocation rules make of one cost line you type: each virtual
        tag's value and the tag key, rule or default that gave it, the rule and segment that claim the line,
        and each lookup table column's value with the tag, entry, pattern or default that gave it, and, for a
        pool split by a business metric, the line's group and each segment's share of it or why it stays
        undistributed. With `draft_virtual_tag_id` it also traces the draft of that tag the console saved,
        which needs `manageTags`; with `candidate_rule` it says whether an unsaved rule would claim the line
        at its priority, which needs what the rule preview needs of its filter. It reads no cost but the
        quantity a split by measured usage needs, and writes nothing. 409 when `draft_virtual_tag_id` names a
        tag without a draft. Needs a token with `viewCostAllocation` on the workspace for every line,
        `manageTags` too to trace a tag's draft (draftVirtualTagId), and `viewCosts` too to try an unsaved
        rule (candidateRule).

        It sends `POST /v1/allocation/trace`.

        Args:
            cost_line: The cost line to trace. A field left out of it counts as empty.
            workspace_id: The workspace whose virtual tags, lookup tables and allocation rules to trace the
                line through. Left out, it is the client's `workspace_id`.
            draft_virtual_tag_id: The virtual tag whose unpublished draft, which the console saves, to trace
                as well. It takes the right to edit virtual tags (`manageTags`). Left out, no draft is traced.
            candidate_rule: An allocation rule that is not saved, to see whether it would claim the line,
                which takes the right to read costs (`viewCosts`). Left out, none is tested.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _TRACE_COST_LINE,
            json=TraceCostLineRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                cost_line=cost_line,
                draft_virtual_tag_id=draft_virtual_tag_id,
                candidate_rule=candidate_rule,
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
