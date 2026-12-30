from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_instant, sent_object
from ..models.cost_measure import CostMeasure

if TYPE_CHECKING:
    from ..models.currency_amount import CurrencyAmount
    from ..models.recorded_month_connection_read_again import (
        RecordedMonthConnectionReadAgain,
    )
    from ..models.recorded_month_later_changes import RecordedMonthLaterChanges
    from ..models.recorded_month_row import RecordedMonthRow


T = TypeVar("T", bound="CostReportRecordedMonth")


@_attrs_define
class CostReportRecordedMonth:
    """
    Attributes:
        month (str): The month, as `YYYY-MM`.
        recorded_at (datetime.datetime): When the month was recorded.
        measure (CostMeasure | str): What the figures measure: `cost`, `usage`, `normalizedUsage` or `count`.
        total_cost (None | str): The month's cost as the report read it then, in `currency`. Null when the cost was in
            more than one currency, and unless `measure` is `cost`.
        total_quantity (float | None): The month's quantity or count as the report read it then. Null when it was in
            more than one unit, and when `measure` is `cost`.
        currency (None | str): The currency of the amounts, as an ISO 4217 code. Null when the cost was in more than one
            currency.
        conversion_notes (list[str]): How each converted amount was converted then, in English.
        unconverted (list[CurrencyAmount] | None): The cost that `total_cost` and `breakdown` leave out, one amount per
            currency no exchange rate converted when the month was recorded. Empty when they left nothing out. Null for a
            month recorded before this was kept, where it is not known.
        breakdown (list[RecordedMonthRow]): The figures by group: the report's largest groups and the remainder.
        connections_read_again (list[RecordedMonthConnectionReadAgain]): The connections that still read the month again
            after it was recorded, so the live report's month may still move.
        later_changes (RecordedMonthLaterChanges): What has changed since the month was recorded and can explain why the
            live report now differs.
    """

    month: str
    recorded_at: datetime.datetime
    measure: CostMeasure | str
    total_cost: None | str
    total_quantity: float | None
    currency: None | str
    conversion_notes: list[str]
    unconverted: list[CurrencyAmount] | None
    breakdown: list[RecordedMonthRow]
    connections_read_again: list[RecordedMonthConnectionReadAgain]
    later_changes: RecordedMonthLaterChanges

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        recorded_at = sent_instant("recorded_at", self.recorded_at)

        measure = self.measure

        total_cost: None | str
        total_cost = self.total_cost

        total_quantity: float | None
        total_quantity = self.total_quantity

        currency: None | str
        currency = self.currency

        conversion_notes = self.conversion_notes

        unconverted: list[dict[str, Any]] | None
        if isinstance(self.unconverted, list):
            unconverted = []
            for unconverted_type_0_item_data in self.unconverted:
                unconverted_type_0_item = sent_object(
                    "unconverted_type_0_item_data", unconverted_type_0_item_data
                )

                unconverted.append(unconverted_type_0_item)

        else:
            unconverted = self.unconverted

        breakdown = []
        for breakdown_item_data in self.breakdown:
            breakdown_item = sent_object("breakdown_item_data", breakdown_item_data)

            breakdown.append(breakdown_item)

        connections_read_again = []
        for connections_read_again_item_data in self.connections_read_again:
            connections_read_again_item = sent_object(
                "connections_read_again_item_data", connections_read_again_item_data
            )

            connections_read_again.append(connections_read_again_item)

        later_changes = sent_object("later_changes", self.later_changes)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "month": month,
                "recordedAt": recorded_at,
                "measure": measure,
                "totalCost": total_cost,
                "totalQuantity": total_quantity,
                "currency": currency,
                "conversionNotes": conversion_notes,
                "unconverted": unconverted,
                "breakdown": breakdown,
                "connectionsReadAgain": connections_read_again,
                "laterChanges": later_changes,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.currency_amount import CurrencyAmount
        from ..models.recorded_month_connection_read_again import (
            RecordedMonthConnectionReadAgain,
        )
        from ..models.recorded_month_later_changes import RecordedMonthLaterChanges
        from ..models.recorded_month_row import RecordedMonthRow

        d = dict(src_dict)
        month = d.pop("month")

        recorded_at = datetime.datetime.fromisoformat(d.pop("recordedAt"))

        measure = d.pop("measure")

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

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        conversion_notes = cast(list[str], d.pop("conversionNotes"))

        def _parse_unconverted(data: object) -> list[CurrencyAmount] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unconverted_type_0 = []
                _unconverted_type_0 = data
                for unconverted_type_0_item_data in _unconverted_type_0:
                    unconverted_type_0_item = CurrencyAmount.from_dict(
                        unconverted_type_0_item_data
                    )

                    unconverted_type_0.append(unconverted_type_0_item)

                return unconverted_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CurrencyAmount] | None, data)

        unconverted = _parse_unconverted(d.pop("unconverted"))

        breakdown = []
        _breakdown = d.pop("breakdown")
        for breakdown_item_data in _breakdown:
            breakdown_item = RecordedMonthRow.from_dict(breakdown_item_data)

            breakdown.append(breakdown_item)

        connections_read_again = []
        _connections_read_again = d.pop("connectionsReadAgain")
        for connections_read_again_item_data in _connections_read_again:
            connections_read_again_item = RecordedMonthConnectionReadAgain.from_dict(
                connections_read_again_item_data
            )

            connections_read_again.append(connections_read_again_item)

        later_changes = RecordedMonthLaterChanges.from_dict(d.pop("laterChanges"))

        cost_report_recorded_month = cls(
            month=month,
            recorded_at=recorded_at,
            measure=measure,
            total_cost=total_cost,
            total_quantity=total_quantity,
            currency=currency,
            conversion_notes=conversion_notes,
            unconverted=unconverted,
            breakdown=breakdown,
            connections_read_again=connections_read_again,
            later_changes=later_changes,
        )

        return cost_report_recorded_month
