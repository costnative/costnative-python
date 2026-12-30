from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_basis import CostBasis

T = TypeVar("T", bound="TeamReportDefaults")


@_attrs_define
class TeamReportDefaults:
    """
    Attributes:
        saved_filter_id (None | str): The saved filter that new reports of the team's members open with. Members can
            take it off, so it does not limit what they see. Null when there is none.
        cost_basis (CostBasis | str | None): Which cost new reports of the team's members count: `billed`, `effective`,
            `list` or `contracted`. Null when they take the workspace's.
    """

    saved_filter_id: None | str
    cost_basis: CostBasis | str | None

    def to_dict(self) -> dict[str, Any]:
        saved_filter_id: None | str
        saved_filter_id = self.saved_filter_id

        cost_basis: None | str
        cost_basis = self.cost_basis

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "savedFilterId": saved_filter_id,
                "costBasis": cost_basis,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_saved_filter_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId"))

        def _parse_cost_basis(data: object) -> CostBasis | str | None:
            if data is None:
                return data
            return cast(CostBasis | str | None, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis"))

        team_report_defaults = cls(
            saved_filter_id=saved_filter_id,
            cost_basis=cost_basis,
        )

        return team_report_defaults
