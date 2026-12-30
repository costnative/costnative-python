from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar

from attrs import define as _attrs_define

T = TypeVar("T", bound="DeclineSavingsFindingRequest")


@_attrs_define
class DeclineSavingsFindingRequest:
    """
    Attributes:
        reason (str): Why the savings finding is declined. Spaces around it are dropped, and it cannot be blank. At most
            1000 characters.
    """

    reason: str

    def to_dict(self) -> dict[str, Any]:
        reason = self.reason

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "reason": reason,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        reason = d.pop("reason")

        decline_savings_finding_request = cls(
            reason=reason,
        )

        return decline_savings_finding_request
