from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.report_series_type import ReportSeriesType

if TYPE_CHECKING:
    from ..models.report_formula_point import ReportFormulaPoint


T = TypeVar("T", bound="ReportSeriesFigure")


@_attrs_define
class ReportSeriesFigure:
    """
    Attributes:
        letter (str): The letter `formula` names the series by, from `B` to `F`.
        type_ (ReportSeriesType | str): What the series shows: `cost`, a `businessMetric` or a `budget`.
        unit (None | str): The unit of its figures: a currency code, a usage unit, `resources` or the business metric's
            unit. Null when it holds more than one.
        total (None | str): Its figure for the whole window. Null when it has none or holds more than one currency or
            unit.
        shift_bins (int): How many of the report's bins back it was read.
        series (list[ReportFormulaPoint]): Its figure in each bin.
    """

    letter: str
    type_: ReportSeriesType | str
    unit: None | str
    total: None | str
    shift_bins: int
    series: list[ReportFormulaPoint]

    def to_dict(self) -> dict[str, Any]:
        letter = self.letter

        type_ = self.type_

        unit: None | str
        unit = self.unit

        total: None | str
        total = self.total

        shift_bins = self.shift_bins

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "letter": letter,
                "type": type_,
                "unit": unit,
                "total": total,
                "shiftBins": shift_bins,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_point import ReportFormulaPoint

        d = dict(src_dict)
        letter = d.pop("letter")

        type_ = d.pop("type")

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

        shift_bins = d.pop("shiftBins")

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPoint.from_dict(series_item_data)

            series.append(series_item)

        report_series_figure = cls(
            letter=letter,
            type_=type_,
            unit=unit,
            total=total,
            shift_bins=shift_bins,
            series=series,
        )

        return report_series_figure
