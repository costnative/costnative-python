from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="ClickHouseCloudMetricQueryRequest")


@_attrs_define
class ClickHouseCloudMetricQueryRequest:
    """
    Attributes:
        endpoint_id (str): The ID of the query endpoint, a UUID.
    """

    endpoint_id: str

    def to_dict(self) -> dict[str, Any]:
        endpoint_id = self.endpoint_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "endpointId": endpoint_id,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        endpoint_id = d.pop("endpointId")

        click_house_cloud_metric_query_request = cls(
            endpoint_id=endpoint_id,
        )

        return click_house_cloud_metric_query_request
