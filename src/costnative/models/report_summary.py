from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.cost_measure import CostMeasure
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.currency_conversion_summary import CurrencyConversionSummary
    from ..models.report_grouping import ReportGrouping
    from ..models.unit_quantity import UnitQuantity


T = TypeVar("T", bound="ReportSummary")


@_attrs_define
class ReportSummary:
    """
    Attributes:
        total_cost (None | str): The cost over the window, in `currency`. It never counts an estimate. Null when the
            window holds more than one currency and the workspace converts none, and unless the report measures cost.
        total_quantity (float | None): The quantity used or the number counted over the window. Null when the report
            measures cost, and when the quantities are in more than one unit, which `totals_by_unit` lists.
        previous_cost (None | str): The cost over the window compared with. When `compared_through_date` cuts the
            report's window short, it covers only as many days of the earlier one. Null when nothing is compared, and unless
            the report measures cost.
        previous_quantity (float | None): The quantity used or the number counted over the window compared with, cut
            short as `previous_cost` is. Null when nothing is compared and when the report measures cost.
        change_percent (float | None): The change in percent of `previous_cost`, or of `previous_quantity`. Null when
            that is zero or nothing is compared.
        compared_through_date (datetime.date | None): The last day the change covers, when the window holds later days
            whose cost is still arriving. Null when the whole windows are compared.
        compared_cost (None | str): The cost of the window through `compared_through_date`, which `change_percent`
            compares with `previous_cost`. Null when the whole windows are compared, where `total_cost` is that figure, and
            unless the report measures cost.
        compared_quantity (float | None): The quantity used or the number counted through `compared_through_date`, which
            `change_percent` compares with `previous_quantity`. Null when the whole windows are compared, where
            `total_quantity` is that figure, and when the report measures cost.
        previous_compared_through_date (datetime.date | None): The last day of the window compared with that
            `previous_cost` or `previous_quantity` covers. Null when the whole windows are compared, and when no day of the
            report's window has settled yet.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the window holds more than
            one currency and the workspace converts none.
        currency_conversion (CurrencyConversionSummary): How the amounts were converted, and the cost no exchange rate
            converts.
        measure (CostMeasure | str): What the report measures: `cost`, `usage`, `normalizedUsage` or `count`. For
            anything but `cost`, `total_quantity` and its siblings hold the figures and the cost fields are `null`.
        count_of (None | ReportGrouping): The dimension whose distinct values a `count` counts. Null when it counts
            resources, and for any other measure.
        totals_by_unit (list[UnitQuantity]): The quantity used, by unit. Empty unless the report measures usage.
        total_estimated_cost (None | str | Unset): The estimates for the days connections billed by the month have not
            billed yet, on top of `total_cost`. Left out unless asked for with `includeEstimates=true`, when no connection
            in the window has a day to estimate, and when the estimates cannot be stated in the currency of `total_cost`.
    """

    total_cost: None | str
    total_quantity: float | None
    previous_cost: None | str
    previous_quantity: float | None
    change_percent: float | None
    compared_through_date: datetime.date | None
    compared_cost: None | str
    compared_quantity: float | None
    previous_compared_through_date: datetime.date | None
    currency: None | str
    currency_conversion: CurrencyConversionSummary
    measure: CostMeasure | str
    count_of: None | ReportGrouping
    totals_by_unit: list[UnitQuantity]
    total_estimated_cost: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.report_grouping import ReportGrouping

        total_cost: None | str
        total_cost = self.total_cost

        total_quantity: float | None
        total_quantity = self.total_quantity

        previous_cost: None | str
        previous_cost = self.previous_cost

        previous_quantity: float | None
        previous_quantity = self.previous_quantity

        change_percent: float | None
        change_percent = self.change_percent

        compared_through_date: None | str
        if isinstance(self.compared_through_date, datetime.date):
            compared_through_date = sent_day(
                "compared_through_date", self.compared_through_date
            )

        else:
            compared_through_date = self.compared_through_date

        compared_cost: None | str
        compared_cost = self.compared_cost

        compared_quantity: float | None
        compared_quantity = self.compared_quantity

        previous_compared_through_date: None | str
        if isinstance(self.previous_compared_through_date, datetime.date):
            previous_compared_through_date = sent_day(
                "previous_compared_through_date", self.previous_compared_through_date
            )

        else:
            previous_compared_through_date = self.previous_compared_through_date

        currency: None | str
        currency = self.currency

        currency_conversion = sent_object(
            "currency_conversion", self.currency_conversion
        )

        measure = self.measure

        count_of: dict[str, Any] | None
        if isinstance(self.count_of, (ReportGrouping, Mapping)):
            count_of = sent_object("count_of", self.count_of)

        else:
            count_of = self.count_of

        totals_by_unit = []
        for totals_by_unit_item_data in self.totals_by_unit:
            totals_by_unit_item = sent_object(
                "totals_by_unit_item_data", totals_by_unit_item_data
            )

            totals_by_unit.append(totals_by_unit_item)

        total_estimated_cost: None | str | Unset
        if isinstance(self.total_estimated_cost, Unset):
            total_estimated_cost = UNSET
        else:
            total_estimated_cost = self.total_estimated_cost

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "totalCost": total_cost,
                "totalQuantity": total_quantity,
                "previousCost": previous_cost,
                "previousQuantity": previous_quantity,
                "changePercent": change_percent,
                "comparedThroughDate": compared_through_date,
                "comparedCost": compared_cost,
                "comparedQuantity": compared_quantity,
                "previousComparedThroughDate": previous_compared_through_date,
                "currency": currency,
                "currencyConversion": currency_conversion,
                "measure": measure,
                "countOf": count_of,
                "totalsByUnit": totals_by_unit,
            }
        )
        if total_estimated_cost is not UNSET:
            field_dict["totalEstimatedCost"] = total_estimated_cost

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_conversion_summary import CurrencyConversionSummary
        from ..models.report_grouping import ReportGrouping
        from ..models.unit_quantity import UnitQuantity

        d = dict(src_dict)

        def _parse_total_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total_cost = _parse_total_cost(d.pop("totalCost"))

        def _parse_total_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        total_quantity = _parse_total_quantity(d.pop("totalQuantity"))

        def _parse_previous_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_cost = _parse_previous_cost(d.pop("previousCost"))

        def _parse_previous_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        previous_quantity = _parse_previous_quantity(d.pop("previousQuantity"))

        def _parse_change_percent(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        change_percent = _parse_change_percent(d.pop("changePercent"))

        def _parse_compared_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                compared_through_date_type_0 = datetime.date.fromisoformat(data)

                return compared_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        compared_through_date = _parse_compared_through_date(
            d.pop("comparedThroughDate")
        )

        def _parse_compared_cost(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        compared_cost = _parse_compared_cost(d.pop("comparedCost"))

        def _parse_compared_quantity(data: object) -> float | None:
            if data is None:
                return data
            return cast(float | None, data)

        compared_quantity = _parse_compared_quantity(d.pop("comparedQuantity"))

        def _parse_previous_compared_through_date(data: object) -> datetime.date | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_compared_through_date_type_0 = datetime.date.fromisoformat(
                    data
                )

                return previous_compared_through_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None, data)

        previous_compared_through_date = _parse_previous_compared_through_date(
            d.pop("previousComparedThroughDate")
        )

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        currency_conversion = CurrencyConversionSummary.from_dict(
            d.pop("currencyConversion")
        )

        measure = d.pop("measure")

        def _parse_count_of(data: object) -> None | ReportGrouping:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                count_of_type_0 = ReportGrouping.from_dict(data)

                return count_of_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | ReportGrouping, data)

        count_of = _parse_count_of(d.pop("countOf"))

        totals_by_unit = []
        _totals_by_unit = d.pop("totalsByUnit")
        for totals_by_unit_item_data in _totals_by_unit:
            totals_by_unit_item = UnitQuantity.from_dict(totals_by_unit_item_data)

            totals_by_unit.append(totals_by_unit_item)

        def _parse_total_estimated_cost(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        total_estimated_cost = _parse_total_estimated_cost(
            d.pop("totalEstimatedCost", UNSET)
        )

        report_summary = cls(
            total_cost=total_cost,
            total_quantity=total_quantity,
            previous_cost=previous_cost,
            previous_quantity=previous_quantity,
            change_percent=change_percent,
            compared_through_date=compared_through_date,
            compared_cost=compared_cost,
            compared_quantity=compared_quantity,
            previous_compared_through_date=previous_compared_through_date,
            currency=currency,
            currency_conversion=currency_conversion,
            measure=measure,
            count_of=count_of,
            totals_by_unit=totals_by_unit,
            total_estimated_cost=total_estimated_cost,
        )

        return report_summary
