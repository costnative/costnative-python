from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_day, sent_object
from ..models.calculation_display import CalculationDisplay
from ..models.granularity import Granularity

if TYPE_CHECKING:
    from ..models.report_formula_group import ReportFormulaGroup
    from ..models.report_formula_point import ReportFormulaPoint


T = TypeVar("T", bound="CalculationData")


@_attrs_define
class CalculationData:
    """
    Attributes:
        calculation_id (str): The calculation's ID.
        calculation_name (str): The calculation's name.
        display (CalculationDisplay | str): How the figure is shown: as a `number`, or as a `percent`, whose every
            figure here is in percent, so `75` is 75 percent.
        scale (int): How many units the figure is for. Every figure here is already multiplied by it.
        unit (None | str): The unit of the figure: a currency code, a usage unit, or one per the other. Null for a plain
            ratio.
        total (None | str): The figure over the whole window. Null when there is none, such as after a division by zero.
        series (list[ReportFormulaPoint]): The figure in each bin of the cost report. Empty for a report that shows a
            running total, and when `error_message` says why there is no figure.
        previous_total (None | str): The figure over the window the cost report compares with, through the matching day
            when `compared_through_date` is set. Null when the report compares none, and when the plan cut one of the two
            windows.
        compared_total (None | str): The figure over the window through `compared_through_date`, to compare with
            `previous_total`. Null when the whole windows are compared, where `total` is that figure.
        compared_through_date (datetime.date | None): The last day the comparison covers, when the window holds later
            days whose cost is still arriving. Null when the whole windows are compared.
        start_date (datetime.date): The first day of the window.
        end_date (datetime.date): The last day of the window, itself included.
        history_start_date (datetime.date | None): The first day the plan lets you read, when the window began before
            it. Null when the whole window was read.
        granularity (Granularity | str): How the figure is split over time, such as `day` or `month`.
        breakdown (list[ReportFormulaGroup]): The figure over the whole window for each group of the cost report, worked
            out from the group's own cost. Empty when the report has no grouping, and when an input cannot be read.
        error_message (None | str): Why there is no figure, such as an input the token may not read or units that cannot
            be combined. Null when nothing is wrong.
    """

    calculation_id: str
    calculation_name: str
    display: CalculationDisplay | str
    scale: int
    unit: None | str
    total: None | str
    series: list[ReportFormulaPoint]
    previous_total: None | str
    compared_total: None | str
    compared_through_date: datetime.date | None
    start_date: datetime.date
    end_date: datetime.date
    history_start_date: datetime.date | None
    granularity: Granularity | str
    breakdown: list[ReportFormulaGroup]
    error_message: None | str

    def to_dict(self) -> dict[str, Any]:
        calculation_id = self.calculation_id

        calculation_name = self.calculation_name

        display = self.display

        scale = self.scale

        unit: None | str
        unit = self.unit

        total: None | str
        total = self.total

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        previous_total: None | str
        previous_total = self.previous_total

        compared_total: None | str
        compared_total = self.compared_total

        compared_through_date: None | str
        if isinstance(self.compared_through_date, datetime.date):
            compared_through_date = sent_day(
                "compared_through_date", self.compared_through_date
            )

        else:
            compared_through_date = self.compared_through_date

        start_date = sent_day("start_date", self.start_date)

        end_date = sent_day("end_date", self.end_date)

        history_start_date: None | str
        if isinstance(self.history_start_date, datetime.date):
            history_start_date = sent_day("history_start_date", self.history_start_date)

        else:
            history_start_date = self.history_start_date

        granularity = self.granularity

        breakdown = []
        for breakdown_item_data in self.breakdown:
            breakdown_item = sent_object("breakdown_item_data", breakdown_item_data)

            breakdown.append(breakdown_item)

        error_message: None | str
        error_message = self.error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "calculationId": calculation_id,
                "calculationName": calculation_name,
                "display": display,
                "scale": scale,
                "unit": unit,
                "total": total,
                "series": series,
                "previousTotal": previous_total,
                "comparedTotal": compared_total,
                "comparedThroughDate": compared_through_date,
                "startDate": start_date,
                "endDate": end_date,
                "historyStartDate": history_start_date,
                "granularity": granularity,
                "breakdown": breakdown,
                "errorMessage": error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_group import ReportFormulaGroup
        from ..models.report_formula_point import ReportFormulaPoint

        d = dict(src_dict)
        calculation_id = d.pop("calculationId")

        calculation_name = d.pop("calculationName")

        display = d.pop("display")

        scale = d.pop("scale")

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        def _parse_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total = _parse_total(d.pop("total"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPoint.from_dict(series_item_data)

            series.append(series_item)

        def _parse_previous_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        previous_total = _parse_previous_total(d.pop("previousTotal"))

        def _parse_compared_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        compared_total = _parse_compared_total(d.pop("comparedTotal"))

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

        granularity = d.pop("granularity")

        breakdown = []
        _breakdown = d.pop("breakdown")
        for breakdown_item_data in _breakdown:
            breakdown_item = ReportFormulaGroup.from_dict(breakdown_item_data)

            breakdown.append(breakdown_item)

        def _parse_error_message(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        error_message = _parse_error_message(d.pop("errorMessage"))

        calculation_data = cls(
            calculation_id=calculation_id,
            calculation_name=calculation_name,
            display=display,
            scale=scale,
            unit=unit,
            total=total,
            series=series,
            previous_total=previous_total,
            compared_total=compared_total,
            compared_through_date=compared_through_date,
            start_date=start_date,
            end_date=end_date,
            history_start_date=history_start_date,
            granularity=granularity,
            breakdown=breakdown,
            error_message=error_message,
        )

        return calculation_data
