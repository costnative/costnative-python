from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.report_formula_point import ReportFormulaPoint


T = TypeVar("T", bound="ReportFormulaLine")


@_attrs_define
class ReportFormulaLine:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order. Empty for the remainder.
        currency (None | str): The billing currency of the group, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none.
        is_other (bool): Whether it is the remainder: every group past the largest ones, added together.
        unit (None | str): The unit the group's quantity is counted in, such as `GB-Mo`. Null unless the report measures
            usage.
        series (list[ReportFormulaPoint]): The group's figure in each bin.
    """

    values: list[str]
    currency: None | str
    is_other: bool
    unit: None | str
    series: list[ReportFormulaPoint]

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        currency: None | str
        currency = self.currency

        is_other = self.is_other

        unit: None | str
        unit = self.unit

        series = []
        for series_item_data in self.series:
            series_item = sent_object("series_item_data", series_item_data)

            series.append(series_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "currency": currency,
                "isOther": is_other,
                "unit": unit,
                "series": series,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.report_formula_point import ReportFormulaPoint

        d = dict(src_dict)
        values = cast(list[str], d.pop("values"))

        def _parse_currency(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        currency = _parse_currency(d.pop("currency"))

        is_other = d.pop("isOther")

        def _parse_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        unit = _parse_unit(d.pop("unit"))

        series = []
        _series = d.pop("series")
        for series_item_data in _series:
            series_item = ReportFormulaPoint.from_dict(series_item_data)

            series.append(series_item)

        report_formula_line = cls(
            values=values,
            currency=currency,
            is_other=is_other,
            unit=unit,
            series=series,
        )

        return report_formula_line
