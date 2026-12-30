from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiUsagePartialSuccess")


@_attrs_define
class AiUsagePartialSuccess:
    """
    Attributes:
        rejected_data_points (str): How many data points were not counted, as OTLP's JSON encoding writes a 64-bit
            number.
        error_message (None | str | Unset): Why, and what to change.
    """

    rejected_data_points: str
    error_message: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        rejected_data_points = self.rejected_data_points

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "rejectedDataPoints": rejected_data_points,
            }
        )
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rejected_data_points = d.pop("rejectedDataPoints")

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))

        ai_usage_partial_success = cls(
            rejected_data_points=rejected_data_points,
            error_message=error_message,
        )

        return ai_usage_partial_success
