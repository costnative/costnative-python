"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day
from ..models.commitment import Commitment
from ..models.commitment_coverage import CommitmentCoverage
from ..models.commitment_expiry_status import CommitmentExpiryStatus
from ..models.commitment_grouping import CommitmentGrouping
from ..models.commitment_page import CommitmentPage
from ..models.commitment_payment_option import CommitmentPaymentOption
from ..models.commitment_type import CommitmentType
from ..models.date_range import DateRange
from ..models.granularity import Granularity
from ..models.on_demand_scope import OnDemandScope
from ..models.provider_key import ProviderKey
from ..types import UNSET, Unset

_GET_COVERAGE: Operation[CommitmentCoverage] = Operation(
    "commitments.get_coverage",
    "GET",
    "/v1/commitments/coverage",
    {200: CommitmentCoverage.from_dict},
)
_LIST: Operation[CommitmentPage] = Operation(
    "commitments.list",
    "GET",
    "/v1/commitments",
    {200: CommitmentPage.from_dict},
    largest_page=100,
)


class CommitmentsResource(Resource):
    """The operations of ``client.commitments``."""

    def get_coverage(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        group_by: CommitmentGrouping | str | Unset = UNSET,
        on_demand_scope: OnDemandScope | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CommitmentCoverage:
        """Get commitment coverage.

        Returns how much of the workspace's eligible usage commitments covered, the effective savings rate and
        the commitment left unused over a window, per bin, provider and group and in total, at amortized cost
        in the workspace's target currency. Needs a token with `viewCosts` on the workspace. It also needs
        `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/commitments/coverage`.

        Args:
            workspace_id: The workspace whose commitments are read. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            granularity: The bin each entry of `series` covers. Coverage has no running total and is not read
                by the hour, so `cumulative` and `hour` are refused.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter. Unused commitment belongs to no filtered part of the cost, so
                with a filter `unusedCost` and `utilizationPercent` are null.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            group_by: What each entry is for beside its provider: `provider` alone, or as `GET /v1/costs`
                names a dimension, one `subAccount`, `serviceName`, `region`, `commitmentType` or
                `commitmentId`, the 100 with the largest eligible on-demand value. Unused commitment belongs
                to no account, service or region, so those groupings state none.
            on_demand_scope: Which usage without a commitment counts as on demand: `eligible`, the usage of
                the services a commitment covered in the window, or `all`, every usage but Spot and
                marketplace purchases.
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
                "granularity": granularity,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "groupBy": group_by,
                "onDemandScope": on_demand_scope,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        providers: builtins.list[ProviderKey | str] | None | Unset = UNSET,
        statuses: builtins.list[CommitmentExpiryStatus | str] | None | Unset = UNSET,
        types: builtins.list[CommitmentType | str] | None | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        term_years: int | None | Unset = UNSET,
        payment_options: builtins.list[CommitmentPaymentOption | str]
        | None
        | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Commitment, CommitmentPage]:
        """List commitments.

        Returns the reservations, savings plans and committed use discounts held through the workspace's
        connections, narrowed to the accounts the workspace reads of each, by end date, earliest first and
        those without an end last. It holds at most 5,000: those still running, soonest end first, before
        those that have ended. `meta.unreadConnections` names the Azure connections whose provider refused to
        list theirs, with what to grant. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/commitments`.

        Args:
            workspace_id: The workspace whose commitments are listed. Left out, it is the client's
                `workspace_id`.
            providers: Only the commitments read through a connection of one of these providers. Repeat the
                parameter for several. Left out, every provider counts. At most 109 values.
            statuses: How close the commitment is to its end: `active`, `expiring` within the workspace's
                notice period, `expired` or `unknown`. Repeat the parameter for several. Left out, every
                status counts. At most 4 values.
            types: What the commitment is: `reservation`, `savingsPlan`, `committedUseDiscount` or
                `consumptionCommitment`. Repeat the parameter for several. Left out, every type counts. At
                most 4 values.
            service_names: The services a commitment is for, as its `serviceName` names them, repeated for
                several and compared ignoring case. A commitment that names no service, such as a consumption
                commitment, matches none. At most 50 values. Each value is 1 to 256 characters.
            account_ids: The provider accounts, subscriptions or projects that hold a commitment, as its
                `accountId` names them, repeated for several and compared ignoring case. At most 50 values.
                Each value is 1 to 256 characters.
            regions: The regions a commitment names, as its `region` does, repeated for several and compared
                ignoring case. A commitment that names no region matches none. At most 50 values. Each value
                is 1 to 256 characters.
            term_years: How many years the commitment runs: 1, 3 or 5.
            payment_options: How the commitment is paid: `allUpfront`, `partialUpfront` or `noUpfront`. Repeat
                the parameter for several. Left out, every way counts, and so does a commitment that states
                none. At most 3 values.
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
                    "providers": providers,
                    "statuses": statuses,
                    "types": types,
                    "serviceNames": service_names,
                    "accountIds": account_ids,
                    "regions": regions,
                    "termYears": term_years,
                    "paymentOptions": payment_options,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncCommitmentsResource(AsyncResource):
    """The operations of ``client.commitments``."""

    async def get_coverage(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        date_range: DateRange | str | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        granularity: Granularity | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        saved_filter_id: None | str | Unset = UNSET,
        group_by: CommitmentGrouping | str | Unset = UNSET,
        on_demand_scope: OnDemandScope | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CommitmentCoverage:
        """Get commitment coverage.

        Returns how much of the workspace's eligible usage commitments covered, the effective savings rate and
        the commitment left unused over a window, per bin, provider and group and in total, at amortized cost
        in the workspace's target currency. Needs a token with `viewCosts` on the workspace. It also needs
        `viewCostReports` to read cost through a saved filter.

        It sends `GET /v1/commitments/coverage`.

        Args:
            workspace_id: The workspace whose commitments are read. Left out, it is the client's
                `workspace_id`.
            date_range: The days read, by name, such as `lastMonth`, or `custom` for `start_date` and
                `end_date`. A named range ends on the day the workspace's time zone shows now, and the answer
                holds the dates it stands for. Without it and without dates, the read covers `last30Days`.
            start_date: The first day read. Both dates are sent together, alone or with `dateRange=custom`,
                and refused with any other `date_range`.
            end_date: The last day read, itself included, not before `start_date`. Both dates are sent
                together, alone or with `dateRange=custom`, and refused with any other `date_range`.
            granularity: The bin each entry of `series` covers. Coverage has no running total and is not read
                by the hour, so `cumulative` and `hour` are refused.
            filter_: The cost filter, as its JSON document or as CQL text such as `costs.provider = 'aws' AND
                costs.region LIKE 'eu-%'`; the language is described in the documentation's guide Filter with
                CQL. Omitted means no filter. Unused commitment belongs to no filtered part of the cost, so
                with a filter `unusedCost` and `utilizationPercent` are null.
            saved_filter_id: A saved filter of the workspace to read through, for a filter too long for an
                address. Refused beside `filter_`. The token also needs `viewCostReports` on the workspace.
            group_by: What each entry is for beside its provider: `provider` alone, or as `GET /v1/costs`
                names a dimension, one `subAccount`, `serviceName`, `region`, `commitmentType` or
                `commitmentId`, the 100 with the largest eligible on-demand value. Unused commitment belongs
                to no account, service or region, so those groupings state none.
            on_demand_scope: Which usage without a commitment counts as on demand: `eligible`, the usage of
                the services a commitment covered in the window, or `all`, every usage but Spot and
                marketplace purchases.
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
                "granularity": granularity,
                "filter": filter_,
                "savedFilterId": saved_filter_id,
                "groupBy": group_by,
                "onDemandScope": on_demand_scope,
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        providers: builtins.list[ProviderKey | str] | None | Unset = UNSET,
        statuses: builtins.list[CommitmentExpiryStatus | str] | None | Unset = UNSET,
        types: builtins.list[CommitmentType | str] | None | Unset = UNSET,
        service_names: builtins.list[str] | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        term_years: int | None | Unset = UNSET,
        payment_options: builtins.list[CommitmentPaymentOption | str]
        | None
        | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Commitment, CommitmentPage]:
        """List commitments.

        Returns the reservations, savings plans and committed use discounts held through the workspace's
        connections, narrowed to the accounts the workspace reads of each, by end date, earliest first and
        those without an end last. It holds at most 5,000: those still running, soonest end first, before
        those that have ended. `meta.unreadConnections` names the Azure connections whose provider refused to
        list theirs, with what to grant. Needs a token with `viewCosts` on the workspace.

        It sends `GET /v1/commitments`.

        Args:
            workspace_id: The workspace whose commitments are listed. Left out, it is the client's
                `workspace_id`.
            providers: Only the commitments read through a connection of one of these providers. Repeat the
                parameter for several. Left out, every provider counts. At most 109 values.
            statuses: How close the commitment is to its end: `active`, `expiring` within the workspace's
                notice period, `expired` or `unknown`. Repeat the parameter for several. Left out, every
                status counts. At most 4 values.
            types: What the commitment is: `reservation`, `savingsPlan`, `committedUseDiscount` or
                `consumptionCommitment`. Repeat the parameter for several. Left out, every type counts. At
                most 4 values.
            service_names: The services a commitment is for, as its `serviceName` names them, repeated for
                several and compared ignoring case. A commitment that names no service, such as a consumption
                commitment, matches none. At most 50 values. Each value is 1 to 256 characters.
            account_ids: The provider accounts, subscriptions or projects that hold a commitment, as its
                `accountId` names them, repeated for several and compared ignoring case. At most 50 values.
                Each value is 1 to 256 characters.
            regions: The regions a commitment names, as its `region` does, repeated for several and compared
                ignoring case. A commitment that names no region matches none. At most 50 values. Each value
                is 1 to 256 characters.
            term_years: How many years the commitment runs: 1, 3 or 5.
            payment_options: How the commitment is paid: `allUpfront`, `partialUpfront` or `noUpfront`. Repeat
                the parameter for several. Left out, every way counts, and so does a commitment that states
                none. At most 3 values.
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
                    "providers": providers,
                    "statuses": statuses,
                    "types": types,
                    "serviceNames": service_names,
                    "accountIds": account_ids,
                    "regions": regions,
                    "termYears": term_years,
                    "paymentOptions": payment_options,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
