from __future__ import annotations

from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from ..models.team_visibility import TeamVisibility
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateTeamRequest")


@_attrs_define
class CreateTeamRequest:
    """
    Attributes:
        name (str): The team's name. At most 200 characters.
        description (None | str | Unset): What the team is for, in the words of whoever keeps it. Spaces around it are
            removed, and an empty one is none. At most 500 characters.
        visibility (TeamVisibility | str | Unset): Who can see the team: `organization` for every member who may view
            the organization's members, or `members` for the team's own members and whoever manages teams. API tokens see
            every team. Left out, it is `organization`.
        anomaly_channel_ids (list[str] | Unset): The notification channels that hear of anomalies in the team's
            segments, beside the workspace's own, for a segment that names none itself. Left out or an empty list, there is
            none. At most 20.
    """

    name: str
    description: None | str | Unset = UNSET
    visibility: TeamVisibility | str | Unset = UNSET
    anomaly_channel_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        visibility = self.visibility

        anomaly_channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.anomaly_channel_ids, Unset):
            anomaly_channel_ids = self.anomaly_channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
            }
        )
        if description is not UNSET:
            field_dict["description"] = description
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if anomaly_channel_ids is not UNSET:
            field_dict["anomalyChannelIds"] = anomaly_channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        name = d.pop("name")

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        visibility = d.pop("visibility", UNSET)

        anomaly_channel_ids = cast(list[str], d.pop("anomalyChannelIds", UNSET))

        create_team_request = cls(
            name=name,
            description=description,
            visibility=visibility,
            anomaly_channel_ids=anomaly_channel_ids,
        )

        return create_team_request
