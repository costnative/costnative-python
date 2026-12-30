from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiUsageMetricsExport")


@_attrs_define
class AiUsageMetricsExport:
    """
    Attributes:
        resource_metrics (list[dict[str, Any]] | None | Unset): The exported metrics by the resource they describe, as
            OTLP's JSON encoding writes them.
    """

    resource_metrics: list[dict[str, Any]] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        resource_metrics: list[dict[str, Any]] | None | Unset
        if isinstance(self.resource_metrics, Unset):
            resource_metrics = UNSET
        elif isinstance(self.resource_metrics, list):
            resource_metrics = self.resource_metrics

        else:
            resource_metrics = self.resource_metrics

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if resource_metrics is not UNSET:
            field_dict["resourceMetrics"] = resource_metrics

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_resource_metrics(
            data: object,
        ) -> list[dict[str, Any]] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                resource_metrics_type_0 = cast(list[dict[str, Any]], data)

                return resource_metrics_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[dict[str, Any]] | None | Unset, data)

        resource_metrics = _parse_resource_metrics(d.pop("resourceMetrics", UNSET))

        ai_usage_metrics_export = cls(
            resource_metrics=resource_metrics,
        )

        return ai_usage_metrics_export
