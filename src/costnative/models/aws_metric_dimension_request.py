from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="AwsMetricDimensionRequest")


@_attrs_define
class AwsMetricDimensionRequest:
    """
    Attributes:
        name (str): The dimension's name, such as `FunctionName`.
        value (str): Its value.
    """

    name: str
    value: str

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        value = d.pop("value")

        aws_metric_dimension_request = cls(
            name=name,
            value=value,
        )

        return aws_metric_dimension_request
