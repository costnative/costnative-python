from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from .._values import sent_instant, sent_object

if TYPE_CHECKING:
    from ..models.segment_split import SegmentSplit


T = TypeVar("T", bound="Segment")


@_attrs_define
class Segment:
    """
    Attributes:
        id (str): The segment's ID.
        workspace_id (str): The workspace the segment is in.
        team_id (None | str): The team that owns the segment. Null when the owner is only a `name`, and for a shared
            segment.
        name (None | str): The segment's name: a shared segment's own, or the owner of a direct one that is not a team
            in Costnative. Null when a team owns the segment, and for a shared segment without a name.
        team_name (None | str): The name of the team that owns the segment. Null when `team_id` is.
        product (None | str): The product the segment's cost is for. Null for a shared segment.
        cost_center (None | str): The cost center the segment's cost is booked to. Null for a shared segment.
        is_shared (bool): Whether it is a shared segment: a pool of cost that is split across direct segments and names
            no team, product or cost center.
        split (None | SegmentSplit): How a shared segment's pool is split across direct segments. Null for a direct
            segment.
        anomaly_channel_ids (list[str]): The notification channels that hear of anomalies in the segment, beside the
            workspace's own. When it names none, those of its team stand in.
        created_at (datetime.datetime): When the segment was created.
        updated_at (datetime.datetime | None): When the segment last changed. Null before the first change.
    """

    id: str
    workspace_id: str
    team_id: None | str
    name: None | str
    team_name: None | str
    product: None | str
    cost_center: None | str
    is_shared: bool
    split: None | SegmentSplit
    anomaly_channel_ids: list[str]
    created_at: datetime.datetime
    updated_at: datetime.datetime | None

    etag: str | None = _attrs_field(init=False, default=None, eq=False, repr=False)
    """The version this answer holds, for ``if_match``. ``None`` on one read from a list."""

    def to_dict(self) -> dict[str, Any]:
        from ..models.segment_split import SegmentSplit

        id = self.id

        workspace_id = self.workspace_id

        team_id: None | str
        team_id = self.team_id

        name: None | str
        name = self.name

        team_name: None | str
        team_name = self.team_name

        product: None | str
        product = self.product

        cost_center: None | str
        cost_center = self.cost_center

        is_shared = self.is_shared

        split: dict[str, Any] | None
        if isinstance(self.split, (SegmentSplit, Mapping)):
            split = sent_object("split", self.split)

        else:
            split = self.split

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
                "workspaceId": workspace_id,
                "teamId": team_id,
                "name": name,
                "teamName": team_name,
                "product": product,
                "costCenter": cost_center,
                "isShared": is_shared,
                "split": split,
                "anomalyChannelIds": anomaly_channel_ids,
                "createdAt": created_at,
                "updatedAt": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split import SegmentSplit

        d = dict(src_dict)
        id = d.pop("id")

        workspace_id = d.pop("workspaceId")

        def _parse_team_id(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_id = _parse_team_id(d.pop("teamId"))

        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))

        def _parse_team_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        team_name = _parse_team_name(d.pop("teamName"))

        def _parse_product(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        product = _parse_product(d.pop("product"))

        def _parse_cost_center(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        cost_center = _parse_cost_center(d.pop("costCenter"))

        is_shared = d.pop("isShared")

        def _parse_split(data: object) -> None | SegmentSplit:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_type_0 = SegmentSplit.from_dict(data)

                return split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SegmentSplit, data)

        split = _parse_split(d.pop("split"))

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

        segment = cls(
            id=id,
            workspace_id=workspace_id,
            team_id=team_id,
            name=name,
            team_name=team_name,
            product=product,
            cost_center=cost_center,
            is_shared=is_shared,
            split=split,
            anomaly_channel_ids=anomaly_channel_ids,
            created_at=created_at,
            updated_at=updated_at,
        )

        return segment
