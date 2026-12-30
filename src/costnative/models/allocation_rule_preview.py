from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_basis import CostBasis

if TYPE_CHECKING:
    from ..models.allocation_rule_preview_currency import AllocationRulePreviewCurrency


T = TypeVar("T", bound="AllocationRulePreview")


@_attrs_define
class AllocationRulePreview:
    """
    Attributes:
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        cost_basis (CostBasis | str): Which cost the rule is weighed on. Always `billed`.
        currencies (list[AllocationRulePreviewCurrency]): What the rule would move in each billing currency.
    """

    start_date: datetime.date
    end_date: datetime.date
    history_start_date: datetime.date | None
    cost_basis: CostBasis | str
    currencies: list[AllocationRulePreviewCurrency]

    def to_dict(self) -> dict[str, Any]:
        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        cost_basis = self.cost_basis

        currencies = []
        for currencies_item_data in self.currencies:
            currencies_item = sent_object("currencies_item_data", currencies_item_data)

            currencies.append(currencies_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "startDate": start_date,
                "endDate": end_date,
                "historyStartDate": history_start_date,
                "costBasis": cost_basis,
                "currencies": currencies,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.allocation_rule_preview_currency import (
            AllocationRulePreviewCurrency,
        )

        d = dict(src_dict)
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

        currencies = []
        _currencies = d.pop("currencies")
        for currencies_item_data in _currencies:
            currencies_item = AllocationRulePreviewCurrency.from_dict(
                currencies_item_data
            )

            currencies.append(currencies_item)

        allocation_rule_preview = cls(
            start_date=start_date,
            end_date=end_date,
            history_start_date=history_start_date,
            cost_basis=cost_basis,
            currencies=currencies,
        )

        return allocation_rule_preview
