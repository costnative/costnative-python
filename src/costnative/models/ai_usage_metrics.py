from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage_partial_success import AiUsagePartialSuccess


T = TypeVar("T", bound="AiUsageMetrics")


@_attrs_define
class AiUsageMetrics:
    """
    Attributes:
        partial_success (AiUsagePartialSuccess | None | Unset): Which data points were not counted. Sending them again
            does not change that. It is there only when some were not.
    """

    partial_success: AiUsagePartialSuccess | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.ai_usage_partial_success import AiUsagePartialSuccess

        partial_success: dict[str, Any] | None | Unset
        if isinstance(self.partial_success, Unset):
            partial_success = UNSET
        elif isinstance(self.partial_success, (AiUsagePartialSuccess, Mapping)):
            partial_success = sent_object("partial_success", self.partial_success)

        else:
            partial_success = self.partial_success

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if partial_success is not UNSET:
            field_dict["partialSuccess"] = partial_success

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_usage_partial_success import AiUsagePartialSuccess

        d = dict(src_dict)

        def _parse_partial_success(
            data: object,
        ) -> AiUsagePartialSuccess | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                partial_success_type_0 = AiUsagePartialSuccess.from_dict(data)

                return partial_success_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AiUsagePartialSuccess | None | Unset, data)

        partial_success = _parse_partial_success(d.pop("partialSuccess", UNSET))

        ai_usage_metrics = cls(
            partial_success=partial_success,
        )

        return ai_usage_metrics
