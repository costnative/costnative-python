from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

T = TypeVar("T", bound="KubernetesRequestQuantity")


@_attrs_define
class KubernetesRequestQuantity:
    """
    Attributes:
        current (None | str): The request today, as a manifest writes it, such as `250m` or `512Mi`. Null when it is no
            whole number of millicores or mebibytes.
        recommended (str): The request to set, as a manifest writes it, such as `250m` or `512Mi`.
    """

    current: None | str
    recommended: str

    def to_dict(self) -> dict[str, Any]:
        current: None | str
        current = self.current

        recommended = self.recommended

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "current": current,
                "recommended": recommended,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_current(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        current = _parse_current(d.pop("current"))

        recommended = d.pop("recommended")

        kubernetes_request_quantity = cls(
            current=current,
            recommended=recommended,
        )

        return kubernetes_request_quantity
