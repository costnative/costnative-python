from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.big_query_job_page_meta import BigQueryJobPageMeta
    from ..models.big_query_job_row import BigQueryJobRow
    from ..models.pagination_links import PaginationLinks


T = TypeVar("T", bound="BigQueryJobPage")


@_attrs_define
class BigQueryJobPage:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request.
        data (list[BigQueryJobRow]): The page's jobs, or values of the label they are grouped by, in the order asked
            for.
        meta (BigQueryJobPageMeta): What the whole window covers, not only this page.
    """

    links: PaginationLinks
    data: list[BigQueryJobRow]
    meta: BigQueryJobPageMeta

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
        from ..models.big_query_job_page_meta import BigQueryJobPageMeta
        from ..models.big_query_job_row import BigQueryJobRow
        from ..models.pagination_links import PaginationLinks

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = BigQueryJobRow.from_dict(data_item_data)

            data.append(data_item)

        meta = BigQueryJobPageMeta.from_dict(d.pop("meta"))

        big_query_job_page = cls(
            links=links,
            data=data,
            meta=meta,
        )

        return big_query_job_page
