from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="ReportSchedulePreviewFigures")


@_attrs_define
class ReportSchedulePreviewFigures:
    """
    Attributes:
        period (None | str): The first and the last day the cost report covers, as the message writes them. Null when no
            widget of a dashboard has a period.
        total (None | str): The cost over the window, as the message writes it. Null when it is in more than one
            currency.
        change (None | str): The change from the window compared with, as an amount and in percent. Null when nothing is
            compared.
        data_through_text (None | str): The latest day cost has been delivered for, as the message writes it, which is
            what the `{dataThrough}` of a `text` section stands for. Null until there is any.
    """

    period: None | str
    total: None | str
    change: None | str
    data_through_text: None | str

    def to_dict(self) -> dict[str, Any]:
        period: None | str
        period = self.period

        total: None | str
        total = self.total

        change: None | str
        change = self.change

        data_through_text: None | str
        data_through_text = self.data_through_text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "period": period,
                "total": total,
                "change": change,
                "dataThroughText": data_through_text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_period(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        period = _parse_period(d.pop("period"))

        def _parse_total(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        total = _parse_total(d.pop("total"))

        def _parse_change(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        change = _parse_change(d.pop("change"))

        def _parse_data_through_text(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        data_through_text = _parse_data_through_text(d.pop("dataThroughText"))

        report_schedule_preview_figures = cls(
            period=period,
            total=total,
            change=change,
            data_through_text=data_through_text,
        )

        return report_schedule_preview_figures
