from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant
from ..models.savings_finding_source import SavingsFindingSource

T = TypeVar("T", bound="SavingsDeclineRule")


@_attrs_define
class SavingsDeclineRule:
    """
    Attributes:
        id (str): The decline rule's ID.
        workspace_id (str): The workspace the decline rule is in.
        source (SavingsFindingSource | str): The source whose savings findings the rule declines.
        recommendation_type (str): What the source calls the recommendation, such as `Rightsize/Ec2Instance`.
        account_id (None | str): The provider account whose savings findings the rule declines. Null for every account.
        reason (str): Why the savings findings are declined.
        end_date (datetime.date | None): The last day the rule stands, itself included, in the workspace's time zone.
            Null when it does not end. A rule past this day declines nothing, and stays until it is deleted or a new rule
            for the same savings findings is created.
        created_at (datetime.datetime): When the decline rule was created.
    """

    id: str
    workspace_id: str
    source: SavingsFindingSource | str
    recommendation_type: str
    account_id: None | str
    reason: str
    end_date: datetime.date | None
    created_at: datetime.datetime

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        workspace_id = self.workspace_id

        source = self.source

        recommendation_type = self.recommendation_type

        account_id: None | str
        account_id = self.account_id

        reason = self.reason

        end_date: None | str
        if isinstance(self.end_date, datetime.date):
            end_date = sent_day("end_date", self.end_date)

        else:
            end_date = self.end_date

        created_at = sent_instant("created_at", self.created_at)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "workspaceId": workspace_id,
                "source": source,
                "recommendationType": recommendation_type,
                "accountId": account_id,
                "reason": reason,
                "endDate": end_date,
                "createdAt": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        source = d.pop("source")

        recommendation_type = d.pop("recommendationType")

        def _parse_account_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        account_id = _parse_account_id(d.pop("accountId"))

        reason = d.pop("reason")

        def _parse_end_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                end_date_type_0 = datetime.date.fromisoformat(data)

                return end_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        end_date = _parse_end_date(d.pop("endDate"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        savings_decline_rule = cls(
            id=id,
            workspace_id=workspace_id,
            source=source,
            recommendation_type=recommendation_type,
            account_id=account_id,
            reason=reason,
            end_date=end_date,
            created_at=created_at,
        )

        return savings_decline_rule
