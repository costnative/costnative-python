from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportFormulaGroup")


@_attrs_define
class ReportFormulaGroup:
    """
    Attributes:
        values (list[str]): The group's value for each dimension of `groupBy`, in order. Empty for the remainder.
        currency (None | str): The billing currency of the group, as an ISO 4217 code. Null unless the window holds more
            than one currency and the workspace converts none.
        is_other (bool): Whether it is the remainder: every group past the largest ones, added together.
        unit (None | str): The unit the group's quantity is counted in, such as `GB-Mo`. Null unless the report measures
            usage.
        total (None | str): The group's figure for the whole window. Null when it has none.
    """

    values: list[str]
    currency: None | str
    is_other: bool
    unit: None | str
    total: None | str

    def to_dict(self) -> dict[str, Any]:
        values = self.values

        currency: None | str
        currency = self.currency

        is_other = self.is_other

        unit: None | str
        unit = self.unit

        total: None | str
        total = self.total

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
                "currency": currency,
                "isOther": is_other,
                "unit": unit,
                "total": total,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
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

        def _parse_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total = _parse_total(d.pop("total"))

        report_formula_group = cls(
            values=values,
            currency=currency,
            is_other=is_other,
            unit=unit,
            total=total,
        )

        return report_formula_group
