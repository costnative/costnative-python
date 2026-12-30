from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.langfuse_metric_feature import LangfuseMetricFeature
from ..models.langfuse_metric_measure import LangfuseMetricMeasure
from ..types import UNSET, Unset

T = TypeVar("T", bound="LangfuseMetricQueryRequest")


@_attrs_define
class LangfuseMetricQueryRequest:
    """
    Attributes:
        measure (LangfuseMetricMeasure | str): What is read: `tokens` or `cost`.
        feature (LangfuseMetricFeature | str): What names the feature: `traceName`, `promptName` or `tag`.
        tag_prefix (None | str | Unset): The start of the tags that name a feature, only with the feature `tag`.
    """

    measure: LangfuseMetricMeasure | str
    feature: LangfuseMetricFeature | str
    tag_prefix: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        measure = self.measure

        feature = self.feature

        tag_prefix: None | str | Unset
        if isinstance(self.tag_prefix, Unset):
            tag_prefix = UNSET
        else:
            tag_prefix = self.tag_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measure": measure,
                "feature": feature,
            }
        )
        if tag_prefix is not UNSET:
            field_dict["tagPrefix"] = tag_prefix

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        measure = d.pop("measure")

        feature = d.pop("feature")

        def _parse_tag_prefix(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tag_prefix = _parse_tag_prefix(d.pop("tagPrefix", UNSET))

        langfuse_metric_query_request = cls(
            measure=measure,
            feature=feature,
            tag_prefix=tag_prefix,
        )

        return langfuse_metric_query_request
