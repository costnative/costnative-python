from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="PaginationLinks")


@_attrs_define
class PaginationLinks:
    """
    Attributes:
        self_ (str): This page.
        first (None | str): The first page, on every page of the list.
        prev (None | str): The page before. Null on the first page.
        next_ (None | str): The next page. Null on the last page.
        last (None | str): The last page. Null when the number of items is not known.
    """

    self_: str
    first: None | str
    prev: None | str
    next_: None | str
    last: None | str

    def to_dict(self) -> dict[str, Any]:
        self_ = self.self_

        first: None | str
        first = self.first

        prev: None | str
        prev = self.prev

        next_: None | str
        next_ = self.next_

        last: None | str
        last = self.last

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "self": self_,
                "first": first,
                "prev": prev,
                "next": next_,
                "last": last,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        self_ = d.pop("self")

        def _parse_first(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        first = _parse_first(d.pop("first"))

        def _parse_prev(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        prev = _parse_prev(d.pop("prev"))

        def _parse_next_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        next_ = _parse_next_(d.pop("next"))

        def _parse_last(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        last = _parse_last(d.pop("last"))

        pagination_links = cls(
            self_=self_,
            first=first,
            prev=prev,
            next_=next_,
            last=last,
        )

        return pagination_links
