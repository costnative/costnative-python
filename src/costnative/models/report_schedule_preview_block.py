from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.report_schedule_preview_block_type import ReportSchedulePreviewBlockType

T = TypeVar("T", bound="ReportSchedulePreviewBlock")


@_attrs_define
class ReportSchedulePreviewBlock:
    """
    Attributes:
        type_ (ReportSchedulePreviewBlockType | str): What the section holds: the `summary`, the `topGroups`, the
            `changes`, the `alerts` that fired, your own `text`, a `divider` or `savings`. A dashboard's run has one
            `widget` for each of its widgets.
        title (None | str): The section's heading. Null for a `summary`, a `text` and a `divider`.
        text (str): The section's text, one line for each item, a deeper level of `changes` marked with `↳`. Empty for a
            `divider` and for a `summary`, whose text is in `figures`.
    """

    type_: ReportSchedulePreviewBlockType | str
    title: None | str
    text: str

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        title: None | str
        title = self.title

        text = self.text

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "title": title,
                "text": text,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        type_ = d.pop("type")

        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))

        text = d.pop("text")

        report_schedule_preview_block = cls(
            type_=type_,
            title=title,
            text=text,
        )

        return report_schedule_preview_block
