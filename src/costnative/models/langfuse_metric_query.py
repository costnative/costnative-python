from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.langfuse_metric_feature import LangfuseMetricFeature
from ..models.langfuse_metric_measure import LangfuseMetricMeasure

T = TypeVar("T", bound="LangfuseMetricQuery")


@_attrs_define
class LangfuseMetricQuery:
    """
    Attributes:
        measure (LangfuseMetricMeasure | str): What is read: `tokens` or `cost`.
        feature (LangfuseMetricFeature | str): What names the feature: `traceName`, `promptName` or `tag`.
        tag_prefix (None | str): The start of the tags that name a feature. Null when none is set.
    """

    measure: LangfuseMetricMeasure | str
    feature: LangfuseMetricFeature | str
    tag_prefix: None | str

    def to_dict(self) -> dict[str, Any]:
        measure = self.measure

        feature = self.feature

        tag_prefix: None | str
        tag_prefix = self.tag_prefix

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "measure": measure,
                "feature": feature,
                "tagPrefix": tag_prefix,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        measure = d.pop("measure")

        feature = d.pop("feature")

        def _parse_tag_prefix(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        tag_prefix = _parse_tag_prefix(d.pop("tagPrefix"))

        langfuse_metric_query = cls(
            measure=measure,
            feature=feature,
            tag_prefix=tag_prefix,
        )

        return langfuse_metric_query
