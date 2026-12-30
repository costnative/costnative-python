from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object

if TYPE_CHECKING:
    from ..models.currency_conversion_summary import CurrencyConversionSummary
    from ..models.virtual_tag_preview_value import VirtualTagPreviewValue
    from ..models.virtual_tag_rule_overlap import VirtualTagRuleOverlap


T = TypeVar("T", bound="VirtualTagPreview")


@_attrs_define
class VirtualTagPreview:
    """
    Attributes:
        total_cost (None | str): The cost over the window, in `currency`. Null when the window holds more than one
            currency and the workspace converts none.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        values (list[VirtualTagPreviewValue]): The cost of each value the virtual tag would have, the largest first and
            at most 50. Cost that no tag key and no rule matches has a null `value`, even when the virtual tag has a
            default.
        other_cost (None | str): The cost of all values that `values` leaves out, together. Zero when it leaves out
            none. Null when the window holds more than one currency and the workspace converts none.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        currency_conversion (CurrencyConversionSummary): How the amounts were converted between currencies.
        rules (list[VirtualTagRuleOverlap]): What each rule matches and how much of it the tag keys and rules before it
            already took, in `rules_currency` and in the order of the rules.
        rules_currency (None | str): The currency of the amounts in `rules`, as an ISO 4217 code. Null when the window
            holds no cost.
    """

    total_cost: None | str
    currency: None | str
    start_date: datetime.date
    end_date: datetime.date
    values: list[VirtualTagPreviewValue]
    other_cost: None | str
    history_start_date: datetime.date | None
    currency_conversion: CurrencyConversionSummary
    rules: list[VirtualTagRuleOverlap]
    rules_currency: None | str

    def to_dict(self) -> dict[str, Any]:
        total_cost: None | str
        total_cost = self.total_cost

        currency: None | str
        currency = self.currency

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        values = []
        for values_item_data in self.values:
            values_item = sent_object("values_item_data", values_item_data)

            values.append(values_item)

        other_cost: None | str
        other_cost = self.other_cost

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        currency_conversion = sent_object(
            "currency_conversion", self.currency_conversion
        )

        rules = []
        for rules_item_data in self.rules:
            rules_item = sent_object("rules_item_data", rules_item_data)

            rules.append(rules_item)

        rules_currency: None | str
        rules_currency = self.rules_currency

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "totalCost": total_cost,
                "currency": currency,
                "startDate": start_date,
                "endDate": end_date,
                "values": values,
                "otherCost": other_cost,
                "historyStartDate": history_start_date,
                "currencyConversion": currency_conversion,
                "rules": rules,
                "rulesCurrency": rules_currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_conversion_summary import CurrencyConversionSummary
        from ..models.virtual_tag_preview_value import VirtualTagPreviewValue
        from ..models.virtual_tag_rule_overlap import VirtualTagRuleOverlap

        d = dict(src_dict)

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        start_date = datetime.date.fromisoformat(d.pop("startDate"))

        end_date = datetime.date.fromisoformat(d.pop("endDate"))

        values = []
        _values = d.pop("values")
        for values_item_data in _values:
            values_item = VirtualTagPreviewValue.from_dict(values_item_data)

            values.append(values_item)

        def _parse_other_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        other_cost = _parse_other_cost(d.pop("otherCost"))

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

        currency_conversion = CurrencyConversionSummary.from_dict(
            d.pop("currencyConversion")
        )

        rules = []
        _rules = d.pop("rules")
        for rules_item_data in _rules:
            rules_item = VirtualTagRuleOverlap.from_dict(rules_item_data)

            rules.append(rules_item)

        def _parse_rules_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        rules_currency = _parse_rules_currency(d.pop("rulesCurrency"))

        virtual_tag_preview = cls(
            total_cost=total_cost,
            currency=currency,
            start_date=start_date,
            end_date=end_date,
            values=values,
            other_cost=other_cost,
            history_start_date=history_start_date,
            currency_conversion=currency_conversion,
            rules=rules,
            rules_currency=rules_currency,
        )

        return virtual_tag_preview
