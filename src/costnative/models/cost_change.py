from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis
from ..models.cost_change_dimension import CostChangeDimension

if TYPE_CHECKING:
    from ..models.cost_change_currency import CostChangeCurrency


T = TypeVar("T", bound="CostChange")


@_attrs_define
class CostChange:
    """
    Attributes:
        workspace_id (str): The workspace whose cost is compared.
        group_by (CostChangeDimension | str): What the change is broken down by: `serviceName`, `resourceName`,
            `subAccount` or `segment`, the one an allocation rule assigns the cost to.
        month (str): The month explained, as `YYYY-MM`.
        start_date (datetime.date): The first day of the month.
        end_date (datetime.date): The last day compared, itself included, which is the month's last settled day while
            later ones are still arriving. It is the day before `start_date` when no day of the month has settled yet.
        previous_start_date (datetime.date): The first day of the period compared with. It has as many days as are
            compared of the month and ends just before it.
        previous_end_date (datetime.date): The last day of the period compared with, itself included, which is the day
            before the month begins.
        cost_basis (CostBasis | str): Which cost is compared: `billed` or `effective`.
        include_credits (bool): Whether credits count.
        include_refunds (bool): Whether refunds and corrections count.
        include_tax (bool): Whether tax counts.
        currencies (list[CostChangeCurrency]): The change for each billing currency. Amounts are never converted here.
    """

    workspace_id: str
    group_by: CostChangeDimension | str
    month: str
    start_date: datetime.date
    end_date: datetime.date
    previous_start_date: datetime.date
    previous_end_date: datetime.date
    cost_basis: CostBasis | str
    include_credits: bool
    include_refunds: bool
    include_tax: bool
    currencies: list[CostChangeCurrency]

    def to_dict(self) -> dict[str, Any]:
        workspace_id = self.workspace_id

        group_by = self.group_by

        month = self.month

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        previous_start_date = sent_day("previous_start_date", self.previous_start_date)

        previous_end_date = sent_day("previous_end_date", self.previous_end_date)

        cost_basis = self.cost_basis

        include_credits = self.include_credits

        include_refunds = self.include_refunds

        include_tax = self.include_tax

        currencies = []
        for currencies_item_data in self.currencies:
            currencies_item = sent_object("currencies_item_data", currencies_item_data)

            currencies.append(currencies_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
                "groupBy": group_by,
                "month": month,
                "startDate": start_date,
                "endDate": end_date,
                "previousStartDate": previous_start_date,
                "previousEndDate": previous_end_date,
                "costBasis": cost_basis,
                "includeCredits": include_credits,
                "includeRefunds": include_refunds,
                "includeTax": include_tax,
                "currencies": currencies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_change_currency import CostChangeCurrency

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        group_by = d.pop("groupBy")

        month = d.pop("month")

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        previous_start_date = datetime.date.fromisoformat(d.pop("previousStartDate"))

        previous_end_date = datetime.date.fromisoformat(d.pop("previousEndDate"))

        cost_basis = d.pop("costBasis")

        include_credits = d.pop("includeCredits")

        include_refunds = d.pop("includeRefunds")

        include_tax = d.pop("includeTax")

        currencies = []
        _currencies = d.pop("currencies")
        for currencies_item_data in _currencies:
            currencies_item = CostChangeCurrency.from_dict(currencies_item_data)

            currencies.append(currencies_item)

        cost_change = cls(
            workspace_id=workspace_id,
            group_by=group_by,
            month=month,
            start_date=start_date,
            end_date=end_date,
            previous_start_date=previous_start_date,
            previous_end_date=previous_end_date,
            cost_basis=cost_basis,
            include_credits=include_credits,
            include_refunds=include_refunds,
            include_tax=include_tax,
            currencies=currencies,
        )

        return cost_change
