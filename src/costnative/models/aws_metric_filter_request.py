from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

from ..models.aws_metric_filter_operator import AwsMetricFilterOperator

T = TypeVar("T", bound="AwsMetricFilterRequest")


@_attrs_define
class AwsMetricFilterRequest:
    """
    Attributes:
        key (str): The label: a dimension, `tag.` and a tag key, or AWS.AccountId for the source account.
        operator (AwsMetricFilterOperator | str): `=` for the value alone, or `!=` for every other.
        value (str): The value it is compared with.
    """

    key: str
    operator: AwsMetricFilterOperator | str
    value: str

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        operator = self.operator

        value = self.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "key": key,
                "operator": operator,
                "value": value,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        key = d.pop("key")

        operator = d.pop("operator")

        value = d.pop("value")

        aws_metric_filter_request = cls(
            key=key,
            operator=operator,
            value=value,
        )

        return aws_metric_filter_request
