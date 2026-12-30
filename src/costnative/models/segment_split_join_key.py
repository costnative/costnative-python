from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.segment_split_join_field import SegmentSplitJoinField

T = TypeVar("T", bound="SegmentSplitJoinKey")


@_attrs_define
class SegmentSplitJoinKey:
    """
    Attributes:
        field (SegmentSplitJoinField | str): The cost field whose value is matched, such as `cluster`.
        tag_key (None | str): The tag key to match by. Null unless `field` is `tag`.
        label_column (str): The metric's label column whose values match the field's exactly.
    """

    field: SegmentSplitJoinField | str
    tag_key: None | str
    label_column: str

    def to_dict(self) -> dict[str, Any]:
        field = self.field

        tag_key: None | str
        tag_key = self.tag_key

        label_column = self.label_column

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "field": field,
                "tagKey": tag_key,
                "labelColumn": label_column,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        field = d.pop("field")

        def _parse_tag_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tag_key = _parse_tag_key(d.pop("tagKey"))

        label_column = d.pop("labelColumn")

        segment_split_join_key = cls(
            field=field,
            tag_key=tag_key,
            label_column=label_column,
        )

        return segment_split_join_key
