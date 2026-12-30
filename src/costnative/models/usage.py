from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object
from ..models.plan_code import PlanCode

if TYPE_CHECKING:
    from ..models.usage_history_entry import UsageHistoryEntry


T = TypeVar("T", bound="Usage")


@_attrs_define
class Usage:
    """
    Attributes:
        month (str): The current month, such as `2026-07`.
        currency (str): The currency of the amounts, as an ISO 4217 code such as `EUR`.
        is_spend_complete (bool): Whether tracked spend counts every currency of the month. `false` when some could not
            be converted.
        unconverted_currencies (list[str]): The currencies no exchange rate converts, whose cost tracked spend leaves
            out.
        collected_record_count (int): How many cost records collected this month count toward the plan's monthly limit.
            A closed month collected again because its provider changed it does not count.
        collected_bytes (int): How much cost data was collected this month, in bytes.
        connection_count (int): How many connections the organization has. Sample data and Kubernetes clusters do not
            count.
        active_user_count (int): How many active members the organization has.
        computed_at (datetime.datetime | None): When the month was last measured. Null before the first time, when every
            figure is 0.
        average_tracked_spend (None | str): The average tracked spend a month over the months in `history`. Null when
            there are none, and unless the token may read costs (`viewCosts`) in every workspace.
        spend_plan_code (None | PlanCode | str): The plan that the organization's tracked spend calls for. Null until it
            was measured.
        history (list[UsageHistoryEntry]): The completed months before this one that decide which plan fits, up to
            three.
        tracked_spend (None | str): The cost of all the organization's connections this month, in `currency`. Null
            unless the token may read costs (`viewCosts`) in every workspace.
    """

    month: str
    currency: str
    is_spend_complete: bool
    unconverted_currencies: list[str]
    collected_record_count: int
    collected_bytes: int
    connection_count: int
    active_user_count: int
    computed_at: datetime.datetime | None
    average_tracked_spend: None | str
    spend_plan_code: None | PlanCode | str
    history: list[UsageHistoryEntry]
    tracked_spend: None | str

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        currency = self.currency

        is_spend_complete = self.is_spend_complete

        unconverted_currencies = self.unconverted_currencies

        collected_record_count = self.collected_record_count

        collected_bytes = self.collected_bytes

        connection_count = self.connection_count

        active_user_count = self.active_user_count

        computed_at: None | str
        if isinstance(self.computed_at, datetime.datetime):
            computed_at = sent_instant("computed_at", self.computed_at)

        else:
            computed_at = self.computed_at

        average_tracked_spend: None | str
        average_tracked_spend = self.average_tracked_spend

        spend_plan_code: None | str
        spend_plan_code = self.spend_plan_code

        history = []
        for history_item_data in self.history:
            history_item = sent_object("history_item_data", history_item_data)

            history.append(history_item)

        tracked_spend: None | str
        tracked_spend = self.tracked_spend

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "currency": currency,
                "isSpendComplete": is_spend_complete,
                "unconvertedCurrencies": unconverted_currencies,
                "collectedRecordCount": collected_record_count,
                "collectedBytes": collected_bytes,
                "connectionCount": connection_count,
                "activeUserCount": active_user_count,
                "computedAt": computed_at,
                "averageTrackedSpend": average_tracked_spend,
                "spendPlanCode": spend_plan_code,
                "history": history,
                "trackedSpend": tracked_spend,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.usage_history_entry import UsageHistoryEntry

        d = dict(src_dict)
        month = d.pop("month")

        currency = d.pop("currency")

        is_spend_complete = d.pop("isSpendComplete")

        unconverted_currencies = cast(list[str], d.pop("unconvertedCurrencies"))

        collected_record_count = d.pop("collectedRecordCount")

        collected_bytes = d.pop("collectedBytes")

        connection_count = d.pop("connectionCount")

        active_user_count = d.pop("activeUserCount")

        def _parse_computed_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                computed_at_type_0 = datetime.datetime.fromisoformat(data)

                return computed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        computed_at = _parse_computed_at(d.pop("computedAt"))

        def _parse_average_tracked_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        average_tracked_spend = _parse_average_tracked_spend(
            d.pop("averageTrackedSpend")
        )

        def _parse_spend_plan_code(data: object) -> None | PlanCode | str:
            if data is None:
                return data
            return cast(None | PlanCode | str, data)

        spend_plan_code = _parse_spend_plan_code(d.pop("spendPlanCode"))

        history = []
        _history = d.pop("history")
        for history_item_data in _history:
            history_item = UsageHistoryEntry.from_dict(history_item_data)

            history.append(history_item)

        def _parse_tracked_spend(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tracked_spend = _parse_tracked_spend(d.pop("trackedSpend"))

        usage = cls(
            month=month,
            currency=currency,
            is_spend_complete=is_spend_complete,
            unconverted_currencies=unconverted_currencies,
            collected_record_count=collected_record_count,
            collected_bytes=collected_bytes,
            connection_count=connection_count,
            active_user_count=active_user_count,
            computed_at=computed_at,
            average_tracked_spend=average_tracked_spend,
            spend_plan_code=spend_plan_code,
            history=history,
            tracked_spend=tracked_spend,
        )

        return usage
