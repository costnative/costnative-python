from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.savings_finding_source import SavingsFindingSource
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSavingsDeclineRuleRequest")


@_attrs_define
class CreateSavingsDeclineRuleRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the decline rule in.
        source (SavingsFindingSource | str): The source whose savings findings the rule declines, as a finding's
            `source` names it. The sources `manual` and `curated` are refused, because a person wrote those findings.
        recommendation_type (str): What the source calls the recommendation, as a savings finding's
            `recommendation_type` names it, compared exactly. Spaces around it are removed. From 1 to 200 characters.
        reason (str): Why these savings findings are declined, which each of them then shows as its `declineReason`.
            Spaces around it are removed. From 1 to 1,000 characters.
        account_id (None | str | Unset): The one provider account whose savings findings the rule declines, as a
            finding's `account_id` names it, compared ignoring case. Left out or null, every account counts. Spaces around
            it are removed. From 1 to 200 characters.
        end_date (datetime.date | None | Unset): The last day the rule stands, itself included, in the workspace's time
            zone, today or later. Left out or null, it does not end.
    """

    workspace_id: str
    source: SavingsFindingSource | str
    recommendation_type: str
    reason: str
    account_id: None | str | Unset = UNSET
    end_date: datetime.date | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        source = self.source

        recommendation_type = self.recommendation_type

        reason = self.reason

        account_id: None | str | Unset
        if isinstance(self.account_id, Unset):
            account_id = UNSET
        else:
            account_id = self.account_id

        end_date: None | str | Unset
        if isinstance(self.end_date, Unset):
            end_date = UNSET
        elif isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "source": source,
                "recommendationType": recommendation_type,
                "reason": reason,
            }
        )
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if end_date is not UNSET:
            field_dict["endDate"] = end_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        source = d.pop("source")

        recommendation_type = d.pop("recommendationType")

        reason = d.pop("reason")

        def _parse_account_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        account_id = _parse_account_id(d.pop("accountId", UNSET))

        def _parse_end_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        end_date = _parse_end_date(d.pop("endDate", UNSET))

        create_savings_decline_rule_request = cls(
            workspace_id=workspace_id,
            source=source,
            recommendation_type=recommendation_type,
            reason=reason,
            account_id=account_id,
            end_date=end_date,
        )

        return create_savings_decline_rule_request
