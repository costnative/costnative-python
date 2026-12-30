from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.billed_resource import BilledResource
    from ..models.billed_resource_page_meta import BilledResourcePageMeta
    from ..models.pagination_links import PaginationLinks


T = TypeVar("T", bound="BilledResourcePage")


@_attrs_define
class BilledResourcePage:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request.
        data (list[BilledResource]): The resources on this page, the largest cost first.
        meta (BilledResourcePageMeta): The days and the cost the figures of every page cover.
    """

    links: PaginationLinks
    data: list[BilledResource]
    meta: BilledResourcePageMeta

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
        from ..models.billed_resource import BilledResource
        from ..models.billed_resource_page_meta import BilledResourcePageMeta
        from ..models.pagination_links import PaginationLinks

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = BilledResource.from_dict(data_item_data)

            data.append(data_item)

        meta = BilledResourcePageMeta.from_dict(d.pop("meta"))

        billed_resource_page = cls(
            links=links,
            data=data,
            meta=meta,
        )

        return billed_resource_page
