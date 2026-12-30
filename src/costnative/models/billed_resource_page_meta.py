from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.cost_basis import CostBasis

T = TypeVar("T", bound="BilledResourcePageMeta")


@_attrs_define
class BilledResourcePageMeta:
    """
    Attributes:
        workspace_id (str): The workspace whose bills name the resources.
        start_date (datetime.date): The first day read.
        end_date (datetime.date): The last day read, itself included.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the last 30 days began
            before it. Null when they were read whole.
        cost_basis (CostBasis | str): Which cost is counted: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
    """

    workspace_id: str
    start_date: datetime.date
    end_date: datetime.date
    history_start_date: datetime.date | None
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "startDate": start_date,
                "endDate": end_date,
                "historyStartDate": history_start_date,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_history_start_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                history_start_date_type_0 = datetime.date.fromisoformat(data)

                return history_start_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        history_start_date = _parse_history_start_date(d.pop("historyStartDate"))

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        billed_resource_page_meta = cls(
            workspace_id=workspace_id,
            start_date=start_date,
            end_date=end_date,
            history_start_date=history_start_date,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
        )

        return billed_resource_page_meta
