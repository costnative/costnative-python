from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.cost_dimension_value import CostDimensionValue
    from ..models.cost_dimension_value_page_meta import CostDimensionValuePageMeta
    from ..models.pagination_links import PaginationLinks


T = TypeVar("T", bound="CostDimensionValuePage")


@_attrs_define
class CostDimensionValuePage:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request.
        data (list[CostDimensionValue]): The page's values, the largest cost first, or by name when `meta.currency` is
            `null`.
        meta (CostDimensionValuePageMeta): What the values are of, on every page the same.
    """

    links: PaginationLinks
    data: list[CostDimensionValue]
    meta: CostDimensionValuePageMeta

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
        from ..models.cost_dimension_value import CostDimensionValue
        from ..models.cost_dimension_value_page_meta import CostDimensionValuePageMeta
        from ..models.pagination_links import PaginationLinks

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = CostDimensionValue.from_dict(data_item_data)

            data.append(data_item)

        meta = CostDimensionValuePageMeta.from_dict(d.pop("meta"))

        cost_dimension_value_page = cls(
            links=links,
            data=data,
            meta=meta,
        )

        return cost_dimension_value_page
