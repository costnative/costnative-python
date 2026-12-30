from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.anomaly_status import AnomalyStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateAnomalyRequest")


@_attrs_define
class UpdateAnomalyRequest:
    """
    Attributes:
        status (AnomalyStatus | str | Unset): Where the anomaly stands: `open`, `acknowledged`, `archived` or `ignored`,
            from any other of them. Once it is set, Costnative no longer archives the anomaly by itself. Left out, it stays
            as it is.
        ignore_reason (None | str | Unset): Why the anomaly is ignored, in your own words. Required with the status
            `ignored` and refused without it. Spaces around it are dropped, and it cannot be blank. At most 500 characters.
    """

    status: AnomalyStatus | str | Unset = UNSET
    ignore_reason: None | str | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        ignore_reason: None | str | Unset
        if isinstance(self.ignore_reason, Unset):
            ignore_reason = UNSET
        else:
            ignore_reason = self.ignore_reason

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if ignore_reason is not UNSET:
            field_dict["ignoreReason"] = ignore_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        status = d.pop("status", UNSET)

        def _parse_ignore_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ignore_reason = _parse_ignore_reason(d.pop("ignoreReason", UNSET))

        update_anomaly_request = cls(
            status=status,
            ignore_reason=ignore_reason,
        )

        return update_anomaly_request
