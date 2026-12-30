from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.commitment import Commitment
    from ..models.commitment_page_meta import CommitmentPageMeta
    from ..models.pagination_links import PaginationLinks


T = TypeVar("T", bound="CommitmentPage")


@_attrs_define
class CommitmentPage:
    """
    Attributes:
        links (PaginationLinks): Links to this page and the ones around it, each with the filters of the request.
        data (list[Commitment]): The page's commitments, by end date, earliest first and those without an end last.
        meta (CommitmentPageMeta): What the whole workspace's list leaves out, whatever the page and the filters.
    """

    links: PaginationLinks
    data: list[Commitment]
    meta: CommitmentPageMeta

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
        from ..models.commitment import Commitment
        from ..models.commitment_page_meta import CommitmentPageMeta
        from ..models.pagination_links import PaginationLinks

        d = dict(src_dict)
        links = PaginationLinks.from_dict(d.pop("links"))

        data = []
        _data = d.pop("data")
        for data_item_data in _data:
            data_item = Commitment.from_dict(data_item_data)

            data.append(data_item)

        meta = CommitmentPageMeta.from_dict(d.pop("meta"))

        commitment_page = cls(
            links=links,
            data=data,
            meta=meta,
        )

        return commitment_page
