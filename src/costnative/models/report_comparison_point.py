from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_instant

T = TypeVar("T", bound="ReportComparisonPoint")


@_attrs_define
class ReportComparisonPoint:
    """
    Attributes:
        date (datetime.date): The first day of the report's bin the point sits beside.
        previous_date (datetime.date): The first day of the bin in the window compared with.
        hour (datetime.datetime | None): The report's hour the point sits beside, as the UTC instant it starts at. Null
            unless the report is by the hour.
        previous_hour (datetime.datetime | None): The hour in the window compared with, as the UTC instant it starts at.
            Null unless the report is by the hour.
        previous_cost (None | str): The cost of that earlier bin, every group together, in `summary.currency`. Null
            unless the report measures cost.
        previous_quantity (float | None): The quantity used or the number counted in that earlier bin, every group
            together. Null when the report measures cost.
    """

    date: datetime.date
    previous_date: datetime.date
    hour: datetime.datetime | None
    previous_hour: datetime.datetime | None
    previous_cost: None | str
    previous_quantity: float | None

    def to_dict(self) -> dict[str, Any]:
        date = sent_day("date", self.date)

        previous_date = sent_day("previous_date", self.previous_date)

        hour: None | str
        if isinstance(self.hour, datetime.datetime):
            hour = sent_instant("hour", self.hour)

        else:
            hour = self.hour

        previous_hour: None | str
        if isinstance(self.previous_hour, datetime.datetime):
            previous_hour = sent_instant("previous_hour", self.previous_hour)

        else:
            previous_hour = self.previous_hour

        previous_cost: None | str
        previous_cost = self.previous_cost

        previous_quantity: float | None
        previous_quantity = self.previous_quantity

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "date": date,
                "previousDate": previous_date,
                "hour": hour,
                "previousHour": previous_hour,
                "previousCost": previous_cost,
                "previousQuantity": previous_quantity,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        date = datetime.date.fromisoformat(d.pop("date"))

        previous_date = datetime.date.fromisoformat(d.pop("previousDate"))

        def _parse_hour(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hour_type_0 = datetime.datetime.fromisoformat(data)

                return hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        hour = _parse_hour(d.pop("hour"))

        def _parse_previous_hour(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                previous_hour_type_0 = datetime.datetime.fromisoformat(data)

                return previous_hour_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        previous_hour = _parse_previous_hour(d.pop("previousHour"))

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

        report_comparison_point = cls(
            date=date,
            previous_date=previous_date,
            hour=hour,
            previous_hour=previous_hour,
            previous_cost=previous_cost,
            previous_quantity=previous_quantity,
        )

        return report_comparison_point
