from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="TranslateCostFilterRequest")


@_attrs_define
class TranslateCostFilterRequest:
    """
    Attributes:
        filter_ (None | str | Unset): The filter as its JSON document or as CQL text. Omitted means no filter.
    """

    filter_: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        filter_: None | str | Unset
        if isinstance(self.filter_, Unset):
            filter_ = UNSET
        else:
            filter_ = self.filter_

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if filter_ is not UNSET:
            field_dict["filter"] = filter_

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_filter_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_ = _parse_filter_(d.pop("filter", UNSET))

        translate_cost_filter_request = cls(
            filter_=filter_,
        )

        return translate_cost_filter_request
