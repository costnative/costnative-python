from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="CostFilterTranslation")


@_attrs_define
class CostFilterTranslation:
    """
    Attributes:
        filter_ (None | str): The cost filter document. Null when the text sent holds no filter.
        filter_query (None | str): The same filter as CQL. Null when the text sent holds no filter.
    """

    filter_: None | str
    filter_query: None | str

    def to_dict(self) -> dict[str, Any]:
        filter_: None | str
        filter_ = self.filter_

        filter_query: None | str
        filter_query = self.filter_query

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "filter": filter_,
                "filterQuery": filter_query,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_filter_(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_ = _parse_filter_(d.pop("filter"))

        def _parse_filter_query(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        filter_query = _parse_filter_query(d.pop("filterQuery"))

        cost_filter_translation = cls(
            filter_=filter_,
            filter_query=filter_query,
        )

        return cost_filter_translation
