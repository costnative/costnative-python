"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_savings_decline_rule_request import CreateSavingsDeclineRuleRequest
from ..models.savings_decline_rule import SavingsDeclineRule
from ..models.savings_decline_rule_page import SavingsDeclineRulePage
from ..models.savings_finding_source import SavingsFindingSource
from ..types import UNSET, Unset

_CREATE: Operation[SavingsDeclineRule] = Operation(
    "savings_decline_rules.create",
    "POST",
    "/v1/savings-decline-rules",
    {201: SavingsDeclineRule.from_dict},
    idempotent=True,
)
_DELETE: Operation[None] = Operation(
    "savings_decline_rules.delete",
    "DELETE",
    "/v1/savings-decline-rules/{savingsDeclineRuleId}",
    {},
)
_GET: Operation[SavingsDeclineRule] = Operation(
    "savings_decline_rules.get",
    "GET",
    "/v1/savings-decline-rules/{savingsDeclineRuleId}",
    {200: SavingsDeclineRule.from_dict},
)
_LIST: Operation[SavingsDeclineRulePage] = Operation(
    "savings_decline_rules.list",
    "GET",
    "/v1/savings-decline-rules",
    {200: SavingsDeclineRulePage.from_dict},
    largest_page=100,
)


class SavingsDeclineRulesResource(Resource):
    """The operations of ``client.savings_decline_rules``."""

    def create(
        self,
        *,
        source: SavingsFindingSource | str,
        recommendation_type: str,
        reason: str,
        workspace_id: str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsDeclineRule:
        """Create savings decline rule.

        Declines every savings finding of one source and recommendation type, in one provider account or in
        all of them: the open ones at once, and each new one before anything is sent about it. A finding a
        person decided stays as it is. It takes sight of all the workspace's cost. A rule is never changed:
        delete it and create another. An ended rule for the same findings is deleted when its successor is
        created. Changes nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-decline-rules`.

        Args:
            source: The source whose savings findings the rule declines, as a finding's `source` names it. The
                sources `manual` and `curated` are refused, because a person wrote those findings.
            recommendation_type: What the source calls the recommendation, as a savings finding's
                `recommendation_type` names it, compared exactly. Spaces around it are removed. From 1 to 200
                characters.
            reason: Why these savings findings are declined, which each of them then shows as its
                `declineReason`. Spaces around it are removed. From 1 to 1,000 characters.
            workspace_id: The workspace to create the decline rule in. Left out, it is the client's
                `workspace_id`.
            account_id: The one provider account whose savings findings the rule declines, as a finding's
                `account_id` names it, compared ignoring case. Left out or null, every account counts. Spaces
                around it are removed. From 1 to 200 characters.
            end_date: The last day the rule stands, itself included, in the workspace's time zone, today or
                later. Left out or null, it does not end.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateSavingsDeclineRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                source=source,
                recommendation_type=recommendation_type,
                reason=reason,
                account_id=account_id,
                end_date=end_date,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        savings_decline_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete savings decline rule.

        Deletes the rule and opens the savings findings it declined again, but for those another rule
        declines. It takes sight of all the workspace's cost. Needs a token with `respondToSavingsFinding` on
        the workspace.

        It sends `DELETE /v1/savings-decline-rules/{savingsDeclineRuleId}`.

        Args:
            savings_decline_rule_id: The savings decline rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(savings_decline_rule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        savings_decline_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsDeclineRule:
        """Get savings decline rule.

        Returns a rule that declines the workspace's savings findings. A reader whom an access policy narrows
        sees a rule for one account only while it declines findings they may see, and any other answers 404.
        Needs a token with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-decline-rules/{savingsDeclineRuleId}`.

        Args:
            savings_decline_rule_id: The savings decline rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            ids=(savings_decline_rule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[SavingsDeclineRule, SavingsDeclineRulePage]:
        """List savings decline rules.

        Returns the rules that decline the workspace's savings findings, newest first, ended ones included
        until they are deleted. A reader whom an access policy narrows sees a rule for one account only while
        it declines findings they may see. Needs a token with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-decline-rules`.

        Args:
            workspace_id: The workspace whose decline rules are listed. Left out, it is the client's
                `workspace_id`.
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
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncSavingsDeclineRulesResource(AsyncResource):
    """The operations of ``client.savings_decline_rules``."""

    async def create(
        self,
        *,
        source: SavingsFindingSource | str,
        recommendation_type: str,
        reason: str,
        workspace_id: str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsDeclineRule:
        """Create savings decline rule.

        Declines every savings finding of one source and recommendation type, in one provider account or in
        all of them: the open ones at once, and each new one before anything is sent about it. A finding a
        person decided stays as it is. It takes sight of all the workspace's cost. A rule is never changed:
        delete it and create another. An ended rule for the same findings is deleted when its successor is
        created. Changes nothing in the cloud. Needs a token with `respondToSavingsFinding` on the workspace.

        It sends `POST /v1/savings-decline-rules`.

        Args:
            source: The source whose savings findings the rule declines, as a finding's `source` names it. The
                sources `manual` and `curated` are refused, because a person wrote those findings.
            recommendation_type: What the source calls the recommendation, as a savings finding's
                `recommendation_type` names it, compared exactly. Spaces around it are removed. From 1 to 200
                characters.
            reason: Why these savings findings are declined, which each of them then shows as its
                `declineReason`. Spaces around it are removed. From 1 to 1,000 characters.
            workspace_id: The workspace to create the decline rule in. Left out, it is the client's
                `workspace_id`.
            account_id: The one provider account whose savings findings the rule declines, as a finding's
                `account_id` names it, compared ignoring case. Left out or null, every account counts. Spaces
                around it are removed. From 1 to 200 characters.
            end_date: The last day the rule stands, itself included, in the workspace's time zone, today or
                later. Left out or null, it does not end.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateSavingsDeclineRuleRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                source=source,
                recommendation_type=recommendation_type,
                reason=reason,
                account_id=account_id,
                end_date=end_date,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        savings_decline_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete savings decline rule.

        Deletes the rule and opens the savings findings it declined again, but for those another rule
        declines. It takes sight of all the workspace's cost. Needs a token with `respondToSavingsFinding` on
        the workspace.

        It sends `DELETE /v1/savings-decline-rules/{savingsDeclineRuleId}`.

        Args:
            savings_decline_rule_id: The savings decline rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(savings_decline_rule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        savings_decline_rule_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> SavingsDeclineRule:
        """Get savings decline rule.

        Returns a rule that declines the workspace's savings findings. A reader whom an access policy narrows
        sees a rule for one account only while it declines findings they may see, and any other answers 404.
        Needs a token with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-decline-rules/{savingsDeclineRuleId}`.

        Args:
            savings_decline_rule_id: The savings decline rule's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            ids=(savings_decline_rule_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[SavingsDeclineRule, SavingsDeclineRulePage]:
        """List savings decline rules.

        Returns the rules that decline the workspace's savings findings, newest first, ended ones included
        until they are deleted. A reader whom an access policy narrows sees a rule for one account only while
        it declines findings they may see. Needs a token with `viewSavingsFindings` on the workspace.

        It sends `GET /v1/savings-decline-rules`.

        Args:
            workspace_id: The workspace whose decline rules are listed. Left out, it is the client's
                `workspace_id`.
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
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
