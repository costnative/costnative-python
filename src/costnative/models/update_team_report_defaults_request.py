from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.cost_basis import CostBasis
from ..types import UNSET, Unset

T = TypeVar("T", bound="UpdateTeamReportDefaultsRequest")


@_attrs_define
class UpdateTeamReportDefaultsRequest:
    """
    Attributes:
        saved_filter_id (None | str | Unset): The saved filter that new reports of the team's members open with. Members
            can take it off, so it does not limit what they see. Null removes it. Left out, it stays as it is.
        cost_basis (CostBasis | str | None | Unset): Which cost new reports of the team's members count: `billed`,
            `effective`, `list` or `contracted`. Null takes the workspace's. Left out, it stays as it is.
    """

    saved_filter_id: None | str | Unset = UNSET
    cost_basis: CostBasis | str | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        saved_filter_id: None | str | Unset
        if isinstance(self.saved_filter_id, Unset):
            saved_filter_id = UNSET
        else:
            saved_filter_id = self.saved_filter_id

        cost_basis: None | str | Unset
        if isinstance(self.cost_basis, Unset):
            cost_basis = UNSET
        else:
            cost_basis = self.cost_basis

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if saved_filter_id is not UNSET:
            field_dict["savedFilterId"] = saved_filter_id
        if cost_basis is not UNSET:
            field_dict["costBasis"] = cost_basis

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)

        def _parse_saved_filter_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        saved_filter_id = _parse_saved_filter_id(d.pop("savedFilterId", UNSET))

        def _parse_cost_basis(data: object) -> CostBasis | str | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(CostBasis | str | None | Unset, data)

        cost_basis = _parse_cost_basis(d.pop("costBasis", UNSET))

        update_team_report_defaults_request = cls(
            saved_filter_id=saved_filter_id,
            cost_basis=cost_basis,
        )

        return update_team_report_defaults_request
