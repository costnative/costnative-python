"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
import datetime
import decimal

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day, sent_decimal
from ..models.decline_savings_finding_request import DeclineSavingsFindingRequest
from ..models.implement_savings_finding_request import ImplementSavingsFindingRequest
from ..models.savings_finding import SavingsFinding
from ..models.savings_finding_page import SavingsFindingPage
from ..models.savings_finding_rating import SavingsFindingRating
from ..models.savings_finding_remediation import SavingsFindingRemediation
from ..models.savings_finding_sort import SavingsFindingSort
from ..models.savings_finding_source import SavingsFindingSource
from ..models.savings_finding_stage import SavingsFindingStage
from ..models.savings_finding_type import SavingsFindingType
from ..models.update_savings_finding_request import UpdateSavingsFindingRequest
from ..types import UNSET, Unset

_ACCEPT: Operation[SavingsFinding] = Operation(
    "savings_findings.accept",
    "POST",
    "/v1/savings-findings/{savingsFindingId}/accept",
    {200: SavingsFinding.from_dict},
)
_DECLINE: Operation[SavingsFinding] = Operation(
    "savings_findings.decline",
    "POST",
    "/v1/savings-findings/{savingsFindingId}/decline",
    {200: SavingsFinding.from_dict},
)
_GET: Operation[SavingsFinding] = Operation(
    "savings_findings.get",
    "GET",
    "/v1/savings-findings/{savingsFindingId}",
    {200: SavingsFinding.from_dict},
)
_GET_REMEDIATION: Operation[SavingsFindingRemediation] = Operation(
    "savings_findings.get_remediation",
    "GET",
    "/v1/savings-findings/{savingsFindingId}/remediation",
    {200: SavingsFindingRemediation.from_dict},
)
_IMPLEMENT: Operation[SavingsFinding] = Operation(
    "savings_findings.implement",
    "POST",
    "/v1/savings-findings/{savingsFindingId}/implement",
    {200: SavingsFinding.from_dict},
)
_LIST: Operation[SavingsFindingPage] = Operation(
    "savings_findings.list",
    "GET",
    "/v1/savings-findings",
    {200: SavingsFindingPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[SavingsFinding] = Operation(
    "savings_findings.update",
    "PATCH",
    "/v1/savings-findings/{savingsFindingId}",
    {200: SavingsFinding.from_dict},
)


class SavingsFindingsResource(Resource):
    """The operations of ``client.savings_findings``."""

    def accept(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Accept savings finding.

        Records that the workspace will act on an open savings finding, which moves it to accepted. Changes
        nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/accept`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _ACCEPT,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def decline(
        self,
        savings_finding_id: str,
        *,
        reason: str,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Decline savings finding.

        Declines an open or accepted savings finding with the reason the workspace gives, which moves it to
        declined. Changes nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/decline`.

        Args:
            savings_finding_id: The savings finding's ID.
            reason: Why the savings finding is declined. Spaces around it are dropped, and it cannot be blank.
                At most 1000 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DECLINE,
            ids=(savings_finding_id,),
            json=DeclineSavingsFindingRequest(reason=reason).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Get savings finding.

        Returns one savings finding of the workspace's savings queue with its evidence and its latest
        measurement. A curated finding is found only on a plan that includes curated savings. Needs a token
        with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings/{savingsFindingId}`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_remediation(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFindingRemediation:
        """Get savings finding remediation.

        Returns the steps that apply one savings finding, as the console shows them under How to apply, and
        for a Kubernetes container's requests the change as data. Costnative runs none of it. Needs a token
        with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings/{savingsFindingId}/remediation`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_REMEDIATION,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def implement(
        self,
        savings_finding_id: str,
        *,
        implemented_date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Mark savings finding implemented.

        Records that the change an accepted savings finding recommends was made, which moves it to
        implemented. Later measurements start from the day of the change, which is today in the workspace's
        time zone unless `implemented_date` names an earlier one. Changes nothing in the cloud. Needs a token
        with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/implement`.

        Args:
            savings_finding_id: The savings finding's ID.
            implemented_date: The day the change was made, in the workspace's time zone, from 90 days back to
                today. Left out or null, it is today.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _IMPLEMENT,
            ids=(savings_finding_id,),
            json=ImplementSavingsFindingRequest(
                implemented_date=implemented_date
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        stages: builtins.list[SavingsFindingStage | str] | None | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        cost_estimate_id: None | str | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        sort: SavingsFindingSort | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[SavingsFinding, SavingsFindingPage]:
        """List savings findings.

        Returns the workspace's savings queue: the savings findings of the stages named, or of every status
        without one, narrowed by sources, types, the connections that generated them, the resources of a cost
        estimate, a minimum monthly saving, the provider accounts and regions a finding names, the UTC days it
        was found on, its owner and its efforts. sort orders them newest first, which is the default, or
        largest saving first. Values of one list are alternatives and the filters all apply. Costnative's
        curated findings are listed only on a plan that includes them. costEstimateId lists the findings whose
        resource equals, ignoring case, an id on one of that estimate's resources. One of connectionIds, a
        costEstimateId or ownerSegmentId the workspace does not have answers 404. Needs a token with
        `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings`.

        Args:
            workspace_id: The workspace whose savings queue is listed. Left out, it is the client's
                `workspace_id`.
            stages: The stages of the queue: `toReview` lists the savings findings whose `status` is `open`,
                `inProgress` the `accepted` and `implemented` ones, `verified` the `verified` ones and
                `closed` the `declined` and `withdrawn` ones, repeated for several. Left out, every status
                counts. At most 4 values.
            sources: Who reported the savings findings: a person, Costnative's own analysis or one of a
                provider's recommendation engines, repeated for several. Left out, every source counts. At
                most 13 values.
            types: What the savings findings recommend, such as a smaller size or a commitment purchase,
                repeated for several. Left out, every finding counts, those that have no kind included. At
                most 9 values.
            connection_ids: The connections whose provider generated the savings findings, each one the
                workspace reads, repeated for several. At most 50 values.
            cost_estimate_id: The cost estimate whose resources the savings findings are on: a finding is
                listed when its resource equals, ignoring case, one of the ids on the estimate's resources.
            min_monthly_saving: The smallest estimated monthly saving listed, 0 or more, compared in each
                savings finding's own currency.
            account_ids: The provider accounts, subscriptions, projects or clusters a savings finding's
                resource is in, as its `accountId` names them, repeated for several and compared ignoring
                case. Not the connections, which `connection_ids` names. At most 50 values. Each value is 1 to
                256 characters.
            regions: The regions a savings finding names, as its `region` does, repeated for several and
                compared ignoring case. A finding that names no region, such as an authored one, matches none.
                At most 50 values. Each value is 1 to 256 characters.
            start_date: The first UTC day a savings finding was found on, inclusive.
            end_date: The last UTC day a savings finding was found on, inclusive.
            found_within_days: The savings findings found in the last this many UTC days, today included. Not
                with `start_date` or `end_date`. From 1 to 365.
            owner_segment_id: The segment that owns the savings findings, as their `owner_segment_id` names
                it, without those a member assigned to someone else.
            owner_name: The owner a member assigned, compared ignoring case. At most one of the three owner
                filters. It cannot be blank. At most 200 characters.
            without_owner: The savings findings with neither an assigned owner nor a segment.
            efforts: The effort the change takes, repeated for several. Left out, every effort counts. At most
                3 values.
            sort: The order: the most recently found first, or the largest estimated monthly saving first,
                compared in each savings finding's own currency.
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
                    "stages": stages,
                    "sources": sources,
                    "types": types,
                    "connectionIds": connection_ids,
                    "costEstimateId": cost_estimate_id,
                    "minMonthlySaving": sent_decimal(
                        "min_monthly_saving", min_monthly_saving
                    ),
                    "accountIds": account_ids,
                    "regions": regions,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "foundWithinDays": found_within_days,
                    "ownerSegmentId": owner_segment_id,
                    "ownerName": owner_name,
                    "withoutOwner": without_owner,
                    "efforts": efforts,
                    "sort": sort,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        savings_finding_id: str,
        *,
        owner_name: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Update savings finding.

        Changes the fields the body names. A field left out keeps its value. Any savings finding not declined
        or withdrawn takes an owner, a provider's or a curated one included, and a provider's daily refresh
        keeps it. An `owner_name` of null takes back the owner a member assigned, and leaves a finding nobody
        assigned an owner as it is. Changes nothing in the cloud. Needs a token with `manageSavingsFindings`
        on the workspace.

        It sends `PATCH /v1/savings-findings/{savingsFindingId}`.

        Args:
            savings_finding_id: The savings finding's ID.
            owner_name: Who answers for the savings finding, in your own words, such as a person or a team.
                Not the finding's own `accountId`. Null takes back the owner a member assigned. Left out, it
                stays as it is. Spaces around it are dropped, and it cannot be blank. At most 200 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(savings_finding_id,),
            json=UpdateSavingsFindingRequest(owner_name=owner_name).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncSavingsFindingsResource(AsyncResource):
    """The operations of ``client.savings_findings``."""

    async def accept(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Accept savings finding.

        Records that the workspace will act on an open savings finding, which moves it to accepted. Changes
        nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/accept`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _ACCEPT,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def decline(
        self,
        savings_finding_id: str,
        *,
        reason: str,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Decline savings finding.

        Declines an open or accepted savings finding with the reason the workspace gives, which moves it to
        declined. Changes nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/decline`.

        Args:
            savings_finding_id: The savings finding's ID.
            reason: Why the savings finding is declined. Spaces around it are dropped, and it cannot be blank.
                At most 1000 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DECLINE,
            ids=(savings_finding_id,),
            json=DeclineSavingsFindingRequest(reason=reason).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Get savings finding.

        Returns one savings finding of the workspace's savings queue with its evidence and its latest
        measurement. A curated finding is found only on a plan that includes curated savings. Needs a token
        with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings/{savingsFindingId}`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_remediation(
        self,
        savings_finding_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFindingRemediation:
        """Get savings finding remediation.

        Returns the steps that apply one savings finding, as the console shows them under How to apply, and
        for a Kubernetes container's requests the change as data. Costnative runs none of it. Needs a token
        with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings/{savingsFindingId}/remediation`.

        Args:
            savings_finding_id: The savings finding's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_REMEDIATION,
            ids=(savings_finding_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def implement(
        self,
        savings_finding_id: str,
        *,
        implemented_date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Mark savings finding implemented.

        Records that the change an accepted savings finding recommends was made, which moves it to
        implemented. Later measurements start from the day of the change, which is today in the workspace's
        time zone unless `implemented_date` names an earlier one. Changes nothing in the cloud. Needs a token
        with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-findings/{savingsFindingId}/implement`.

        Args:
            savings_finding_id: The savings finding's ID.
            implemented_date: The day the change was made, in the workspace's time zone, from 90 days back to
                today. Left out or null, it is today.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _IMPLEMENT,
            ids=(savings_finding_id,),
            json=ImplementSavingsFindingRequest(
                implemented_date=implemented_date
            ).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        stages: builtins.list[SavingsFindingStage | str] | None | Unset = UNSET,
        sources: builtins.list[SavingsFindingSource | str] | None | Unset = UNSET,
        types: builtins.list[SavingsFindingType | str] | None | Unset = UNSET,
        connection_ids: builtins.list[str] | None | Unset = UNSET,
        cost_estimate_id: None | str | Unset = UNSET,
        min_monthly_saving: decimal.Decimal | str | None | Unset = UNSET,
        account_ids: builtins.list[str] | None | Unset = UNSET,
        regions: builtins.list[str] | None | Unset = UNSET,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        found_within_days: int | None | Unset = UNSET,
        owner_segment_id: None | str | Unset = UNSET,
        owner_name: None | str | Unset = UNSET,
        without_owner: bool | Unset = UNSET,
        efforts: builtins.list[SavingsFindingRating | str] | None | Unset = UNSET,
        sort: SavingsFindingSort | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[SavingsFinding, SavingsFindingPage]:
        """List savings findings.

        Returns the workspace's savings queue: the savings findings of the stages named, or of every status
        without one, narrowed by sources, types, the connections that generated them, the resources of a cost
        estimate, a minimum monthly saving, the provider accounts and regions a finding names, the UTC days it
        was found on, its owner and its efforts. sort orders them newest first, which is the default, or
        largest saving first. Values of one list are alternatives and the filters all apply. Costnative's
        curated findings are listed only on a plan that includes them. costEstimateId lists the findings whose
        resource equals, ignoring case, an id on one of that estimate's resources. One of connectionIds, a
        costEstimateId or ownerSegmentId the workspace does not have answers 404. Needs a token with
        `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-findings`.

        Args:
            workspace_id: The workspace whose savings queue is listed. Left out, it is the client's
                `workspace_id`.
            stages: The stages of the queue: `toReview` lists the savings findings whose `status` is `open`,
                `inProgress` the `accepted` and `implemented` ones, `verified` the `verified` ones and
                `closed` the `declined` and `withdrawn` ones, repeated for several. Left out, every status
                counts. At most 4 values.
            sources: Who reported the savings findings: a person, Costnative's own analysis or one of a
                provider's recommendation engines, repeated for several. Left out, every source counts. At
                most 13 values.
            types: What the savings findings recommend, such as a smaller size or a commitment purchase,
                repeated for several. Left out, every finding counts, those that have no kind included. At
                most 9 values.
            connection_ids: The connections whose provider generated the savings findings, each one the
                workspace reads, repeated for several. At most 50 values.
            cost_estimate_id: The cost estimate whose resources the savings findings are on: a finding is
                listed when its resource equals, ignoring case, one of the ids on the estimate's resources.
            min_monthly_saving: The smallest estimated monthly saving listed, 0 or more, compared in each
                savings finding's own currency.
            account_ids: The provider accounts, subscriptions, projects or clusters a savings finding's
                resource is in, as its `accountId` names them, repeated for several and compared ignoring
                case. Not the connections, which `connection_ids` names. At most 50 values. Each value is 1 to
                256 characters.
            regions: The regions a savings finding names, as its `region` does, repeated for several and
                compared ignoring case. A finding that names no region, such as an authored one, matches none.
                At most 50 values. Each value is 1 to 256 characters.
            start_date: The first UTC day a savings finding was found on, inclusive.
            end_date: The last UTC day a savings finding was found on, inclusive.
            found_within_days: The savings findings found in the last this many UTC days, today included. Not
                with `start_date` or `end_date`. From 1 to 365.
            owner_segment_id: The segment that owns the savings findings, as their `owner_segment_id` names
                it, without those a member assigned to someone else.
            owner_name: The owner a member assigned, compared ignoring case. At most one of the three owner
                filters. It cannot be blank. At most 200 characters.
            without_owner: The savings findings with neither an assigned owner nor a segment.
            efforts: The effort the change takes, repeated for several. Left out, every effort counts. At most
                3 values.
            sort: The order: the most recently found first, or the largest estimated monthly saving first,
                compared in each savings finding's own currency.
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
                    "stages": stages,
                    "sources": sources,
                    "types": types,
                    "connectionIds": connection_ids,
                    "costEstimateId": cost_estimate_id,
                    "minMonthlySaving": sent_decimal(
                        "min_monthly_saving", min_monthly_saving
                    ),
                    "accountIds": account_ids,
                    "regions": regions,
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "foundWithinDays": found_within_days,
                    "ownerSegmentId": owner_segment_id,
                    "ownerName": owner_name,
                    "withoutOwner": without_owner,
                    "efforts": efforts,
                    "sort": sort,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        savings_finding_id: str,
        *,
        owner_name: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsFinding:
        """Update savings finding.

        Changes the fields the body names. A field left out keeps its value. Any savings finding not declined
        or withdrawn takes an owner, a provider's or a curated one included, and a provider's daily refresh
        keeps it. An `owner_name` of null takes back the owner a member assigned, and leaves a finding nobody
        assigned an owner as it is. Changes nothing in the cloud. Needs a token with `manageSavingsFindings`
        on the workspace.

        It sends `PATCH /v1/savings-findings/{savingsFindingId}`.

        Args:
            savings_finding_id: The savings finding's ID.
            owner_name: Who answers for the savings finding, in your own words, such as a person or a team.
                Not the finding's own `accountId`. Null takes back the owner a member assigned. Left out, it
                stays as it is. Spaces around it are dropped, and it cannot be blank. At most 200 characters.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(savings_finding_id,),
            json=UpdateSavingsFindingRequest(owner_name=owner_name).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
