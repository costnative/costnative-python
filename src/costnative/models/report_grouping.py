from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_group_dimension import CostGroupDimension

T = TypeVar("T", bound="ReportGrouping")


@_attrs_define
class ReportGrouping:
    """
    Attributes:
        dimension (CostGroupDimension | str): The dimension, such as `serviceName`.
        key (None | str): The tag key for `tag`, the virtual tag's ID for `virtualTag`, or the lookup table's ID and the
            column as `id.column` for `lookupColumn`. Null for every other dimension.
    """

    dimension: CostGroupDimension | str
    key: None | str

    def to_dict(self) -> dict[str, Any]:
        dimension = self.dimension

        key: None | str
        key = self.key

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "dimension": dimension,
                "key": key,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        dimension = d.pop("dimension")

        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))

        report_grouping = cls(
            dimension=dimension,
            key=key,
        )

        return report_grouping
