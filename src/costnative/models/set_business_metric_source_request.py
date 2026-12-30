from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..models.business_metric_source_type import BusinessMetricSourceType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.business_metric_source_query_request import (
        BusinessMetricSourceQueryRequest,
    )


T = TypeVar("T", bound="SetBusinessMetricSourceRequest")


@_attrs_define
class SetBusinessMetricSourceRequest:
    """
    Attributes:
        type_ (BusinessMetricSourceType | str): What fills the metric: `connection`, one of the organization's
            connections, or `aiUsage`, the AI usage the workspace's own tools report.
        query (BusinessMetricSourceQueryRequest): What to read, under the name of the source it is for: the connection's
            `provider`, such as `metronome`, or `aiUsage`. It is stored in a normal form, with the fields left out filled
            in. At most 4,000 characters.
        connection_id (None | str | Unset): The connection to fill the metric from, of a provider that can fill a
            business metric. Required with the type `connection` and refused with `aiUsage`.
    """

    type_: BusinessMetricSourceType | str
    query: BusinessMetricSourceQueryRequest
    connection_id: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_

        query = sent_object("query", self.query)

        connection_id: None | str | Unset
        if isinstance(self.connection_id, Unset):
            connection_id = UNSET
        else:
            connection_id = self.connection_id

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "type": type_,
                "query": query,
            }
        )
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.business_metric_source_query_request import (
            BusinessMetricSourceQueryRequest,
        )

        d = dict(src_dict)
        type_ = d.pop("type")

        query = BusinessMetricSourceQueryRequest.from_dict(d.pop("query"))

        def _parse_connection_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        connection_id = _parse_connection_id(d.pop("connectionId", UNSET))

        set_business_metric_source_request = cls(
            type_=type_,
            query=query,
            connection_id=connection_id,
        )

        return set_business_metric_source_request
