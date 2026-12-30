from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar

from attrs import define as _attrs_define

from .._values import sent_object

if TYPE_CHECKING:
    from ..models.business_metric_value_request import BusinessMetricValueRequest


T = TypeVar("T", bound="ImportBusinessMetricValuesRequest")


@_attrs_define
class ImportBusinessMetricValuesRequest:
    """
    Attributes:
        values (list[BusinessMetricValueRequest]): The values to store. Each takes the place of the one the metric has
            for the same day or hour and the same labels, so sending them again changes nothing. The same day or hour with
            the same labels twice is refused, and one refused value refuses them all. From 1 to 10,000.
    """

    values: list[BusinessMetricValueRequest]

    def to_dict(self) -> dict[str, Any]:
        values = []
        for values_item_data in self.values:
            values_item = sent_object("values_item_data", values_item_data)

            values.append(values_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "values": values,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.business_metric_value_request import BusinessMetricValueRequest

        d = dict(src_dict)
        values = []
        _values = d.pop("values")
        for values_item_data in _values:
            values_item = BusinessMetricValueRequest.from_dict(values_item_data)

            values.append(values_item)

        import_business_metric_values_request = cls(
            values=values,
        )

        return import_business_metric_values_request
