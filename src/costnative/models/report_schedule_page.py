from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.pagination_links import PaginationLinks
    from ..models.report_schedule import ReportSchedule


T = TypeVar("T", bound="ReportSchedulePage")


@_attrs_define
class ReportSchedulePage:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request.
        data (list[ReportSchedule]): The items on this page.
    """

    links: PaginationLinks
    data: list[ReportSchedule]

    def to_dict(self) -> dict[str, Any]:
        links = sent_object("links", self.links)

        data = []
        for data_item_data in self.data:
            data_item = sent_object("data_item_data", data_item_data)

            data.append(data_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "links": links,
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.pagination_links import PaginationLinks
        from ..models.report_schedule import ReportSchedule

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = ReportSchedule.from_dict(data_item_data)

            data.append(data_item)

        report_schedule_page = cls(
            links=links,
            data=data,
        )

        return report_schedule_page
