from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.currency_conversion import CurrencyConversion


T = TypeVar("T", bound="CurrencyConversionSummary")


@_attrs_define
class CurrencyConversionSummary:
    """
    Attributes:
        conversions (list[CurrencyConversion]): Each billing currency whose cost was converted, and how. Empty when
            nothing was.
        unconverted (list[CurrencyAmount]): The cost in other billing currencies that no exchange rate converts, by
            currency. No total counts it.
        totals_by_currency (list[CurrencyAmount]): The total in each billing currency, when there is more than one and
            the workspace converts none. Empty otherwise.
    """

    conversions: list[CurrencyConversion]
    unconverted: list[CurrencyAmount]
    totals_by_currency: list[CurrencyAmount]

    def to_dict(self) -> dict[str, Any]:
        conversions = []
        for conversions_item_data in self.conversions:
            conversions_item = sent_object(
                "conversions_item_data", conversions_item_data
            )

            conversions.append(conversions_item)

        unconverted = []
        for unconverted_item_data in self.unconverted:
            unconverted_item = sent_object(
                "unconverted_item_data", unconverted_item_data
            )

            unconverted.append(unconverted_item)

        totals_by_currency = []
        for totals_by_currency_item_data in self.totals_by_currency:
            totals_by_currency_item = sent_object(
                "totals_by_currency_item_data", totals_by_currency_item_data
            )

            totals_by_currency.append(totals_by_currency_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "conversions": conversions,
                "unconverted": unconverted,
                "totalsByCurrency": totals_by_currency,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.currency_conversion import CurrencyConversion

        d = dict(src_dict)
        conversions = []
        _conversions = d.pop("conversions")
        for conversions_item_data in _conversions:
            conversions_item = CurrencyConversion.from_dict(conversions_item_data)

            conversions.append(conversions_item)

        unconverted = []
        _unconverted = d.pop("unconverted")
        for unconverted_item_data in _unconverted:
            unconverted_item = CurrencyAmount.from_dict(unconverted_item_data)

            unconverted.append(unconverted_item)

        totals_by_currency = []
        _totals_by_currency = d.pop("totalsByCurrency")
        for totals_by_currency_item_data in _totals_by_currency:
            totals_by_currency_item = CurrencyAmount.from_dict(
                totals_by_currency_item_data
            )

            totals_by_currency.append(totals_by_currency_item)

        currency_conversion_summary = cls(
            conversions=conversions,
            unconverted=unconverted,
            totals_by_currency=totals_by_currency,
        )

        return currency_conversion_summary
