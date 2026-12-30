from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.cost_data_meta import CostDataMeta
    from ..models.cost_data_point import CostDataPoint
    from ..models.pagination_links import PaginationLinks


T = TypeVar("T", bound="CostData")


@_attrs_define
class CostData:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request. They
            send the dates of a named range in place of its name, so every page reads the same window.
        data (list[CostDataPoint]): The page's rows, the newest first.
        meta (CostDataMeta): What the whole read covers, not only this page: its window, totals and currency, and how
            the cost is counted.
    """

    links: PaginationLinks
    data: list[CostDataPoint]
    meta: CostDataMeta

    def to_dict(self) -> dict[str, Any]:
        links = sent_object("links", self.links)

        data = []
        for data_item_data in self.data:
            data_item = sent_object("data_item_data", data_item_data)

            data.append(data_item)

        meta = sent_object("meta", self.meta)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "links": links,
                "data": data,
                "meta": meta,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cost_data_meta import CostDataMeta
        from ..models.cost_data_point import CostDataPoint
        from ..models.pagination_links import PaginationLinks

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = CostDataPoint.from_dict(data_item_data)

            data.append(data_item)

        meta = CostDataMeta.from_dict(d.pop("meta"))

        cost_data = cls(
            links=links,
            data=data,
            meta=meta,
        )

        return cost_data
