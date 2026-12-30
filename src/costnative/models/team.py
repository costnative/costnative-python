from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant
from ..models.team_visibility import TeamVisibility

T = TypeVar("T", bound="Team")


@_attrs_define
class Team:
    """
    Attributes:
        id (str): The team's ID.
        name (str): The team's name.
        description (None | str): What the team is for, in the words of whoever keeps it. Null when it has none.
        visibility (TeamVisibility | str): Who can see the team: `organization` for every member who may view the
            organization's members, or `members` for the team's own members and whoever manages teams.
        is_system_team (bool): Whether it is the organization's Everyone team, which every member belongs to and nobody
            can rename or delete.
        member_count (int): How many members the team has. `GET /v1/teams/{teamId}/members` lists them.
        anomaly_channel_ids (list[str]): The notification channels that hear of anomalies in the team's segments, beside
            the workspace's own, for a segment that names none itself.
        created_at (datetime.datetime): When the team was created.
        updated_at (datetime.datetime | None): When the team last changed, its members and workspace access left aside.
            Null before the first change.
    """

    id: str
    name: str
    description: None | str
    visibility: TeamVisibility | str
    is_system_team: bool
    member_count: int
    anomaly_channel_ids: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        description: None | str
        description = self.description

        visibility = self.visibility

        is_system_team = self.is_system_team

        member_count = self.member_count

        anomaly_channel_ids = self.anomaly_channel_ids

        created_at = sent_instant("created_at", self.created_at)

        updated_at: None | str
        if isinstance(self.updated_at, datetime.datetime):
            updated_at = sent_instant("updated_at", self.updated_at)

        else:
            updated_at = self.updated_at

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "id": id,
                "name": name,
                "description": description,
                "visibility": visibility,
                "isSystemTeam": is_system_team,
                "memberCount": member_count,
                "anomalyChannelIds": anomaly_channel_ids,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        name = d.pop("name")

        def _parse_description(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        description = _parse_description(d.pop("description"))

        visibility = d.pop("visibility")

        is_system_team = d.pop("isSystemTeam")

        member_count = d.pop("memberCount")

        anomaly_channel_ids = cast(list[str], d.pop("anomalyChannelIds"))

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))

        def _parse_updated_at(data: object) -> datetime.datetime | None:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                updated_at_type_0 = datetime.datetime.fromisoformat(data)

                return updated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None, data)

        updated_at = _parse_updated_at(d.pop("updatedAt"))

        team = cls(
            id=id,
            name=name,
            description=description,
            visibility=visibility,
            is_system_team=is_system_team,
            member_count=member_count,
            anomaly_channel_ids=anomaly_channel_ids,
            created_at=created_at,
            updated_at=updated_at,
        )

        return team
