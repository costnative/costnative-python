from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.report_formula_group import ReportFormulaGroup
    from ..models.report_formula_line import ReportFormulaLine
    from ..models.report_formula_point import ReportFormulaPoint


T = TypeVar("T", bound="ReportFormulaResult")


@_attrs_define
class ReportFormulaResult:
    """
    Attributes:
        formula (str): The formula, as it was written.
        unit (None | str): The unit of its figures: a currency code, a usage unit, what a count counts, such as
            `resources` or `subAccount`, a business metric's unit, or one of them over another. Null for a plain ratio, when
            a series holds more than one unit, when it adds counts of different things, and when `error_message` says why
            there are no figures.
        total (None | str): The formula's figure for the whole window. Null when it has none.
        series (list[ReportFormulaPoint]): The formula's figure in each bin, over the whole report.
        group_series (list[ReportFormulaLine]): The formula's figure in each bin for every group of the report's
            `series`, the remainder included. Empty for a report with no grouping.
        breakdown (list[ReportFormulaGroup]): The formula's figure for the whole window for every item of the report's
            `breakdown`. Empty for a report with no grouping.
        error_message (None | str): Why the formula has no figures, such as a deleted business metric or units that
            cannot be added. Null when it has them.
    """

    formula: str
    unit: None | str
    total: None | str
    series: list[ReportFormulaPoint]
    group_series: list[ReportFormulaLine]
    breakdown: list[ReportFormulaGroup]
    error_message: None | str

    def to_dict(self) -> dict[str, Any]:
        formula = self.formula

        unit: None | str
        unit = self.unit

        total: None | str
        total = self.total

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        group_series = []
        for group_series_item_data in self.group_series:
            group_series_item = sent_object(
                "group_series_item_data", group_series_item_data
            )

            group_series.append(group_series_item)

        breakdown = []
        for breakdown_item_data in self.breakdown:
            breakdown_item = sent_object("breakdown_item_data", breakdown_item_data)

            breakdown.append(breakdown_item)

        error_message: None | str
        error_message = self.error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "formula": formula,
                "unit": unit,
                "total": total,
                "series": series,
                "groupSeries": group_series,
                "breakdown": breakdown,
                "errorMessage": error_message,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_group import ReportFormulaGroup
        from ..models.report_formula_line import ReportFormulaLine
        from ..models.report_formula_point import ReportFormulaPoint

        d = dict(src_dict)
        formula = d.pop("formula")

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

        group_series = []
        _group_series = d.pop("groupSeries")
        for group_series_item_data in _group_series:
            group_series_item = ReportFormulaLine.from_dict(group_series_item_data)

            group_series.append(group_series_item)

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

        report_formula_result = cls(
            formula=formula,
            unit=unit,
            total=total,
            series=series,
            group_series=group_series,
            breakdown=breakdown,
            error_message=error_message,
        )

        return report_formula_result
