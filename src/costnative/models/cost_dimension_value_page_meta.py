from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day
from ..models.cost_basis import CostBasis
from ..models.date_range import DateRange

T = TypeVar("T", bound="CostDimensionValuePageMeta")


@_attrs_define
class CostDimensionValuePageMeta:
    """
    Attributes:
        workspace_id (str): The workspace the values are read from.
        dimension (str): The dimension listed, as the rows of `GET /v1/costs` name it, such as `serviceName` or
            `tag:team`.
        cost_basis (CostBasis | str): Which cost ranks the values: `billed`, `effective`, `list` or `contracted`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        date_range (DateRange | str | None): The window as a named range, such as `last30Days`. Null when the request
            sent dates.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
    """

    workspace_id: str
    dimension: str
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    start_date: datetime.date
    end_date: datetime.date
    date_range: DateRange | str | None
    history_start_date: datetime.date | None
    currency: None | str

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        dimension = self.dimension

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        date_range: None | str
        date_range = self.date_range

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        currency: None | str
        currency = self.currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "dimension": dimension,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "startDate": start_date,
                "endDate": end_date,
                "dateRange": date_range,
                "historyStartDate": history_start_date,
                "currency": currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        dimension = d.pop("dimension")

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        def _parse_date_range(data: object) -> DateRange | str | None:
            if data is None:
                return data
            return cast(DateRange | str | None, data)

        date_range = _parse_date_range(d.pop("dateRange"))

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

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        cost_dimension_value_page_meta = cls(
            workspace_id=workspace_id,
            dimension=dimension,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            start_date=start_date,
            end_date=end_date,
            date_range=date_range,
            history_start_date=history_start_date,
            currency=currency,
        )

        return cost_dimension_value_page_meta
