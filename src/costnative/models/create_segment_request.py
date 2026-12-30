from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_split_request import SegmentSplitRequest


T = TypeVar("T", bound="CreateSegmentRequest")


@_attrs_define
class CreateSegmentRequest:
    """
    Attributes:
        workspace_id (str): The workspace to create the segment in.
        team_id (None | str | Unset): The team that owns the segment. A segment names exactly one of this and `name`.
            Refused for a shared segment.
        name (None | str | Unset): The segment's name: a shared segment's own, or the owner of a direct one that is not
            a team in Costnative. A segment names exactly one of this and `team_id`. No other shared segment of the
            workspace can have a shared one's name, whatever its case. Spaces around it are removed. At most 200 characters.
        product (None | str | Unset): The product the segment's cost is for. Spaces around it are removed. Required for
            a direct segment, refused for a shared one. At most 200 characters.
        cost_center (None | str | Unset): The cost center the segment's cost is booked to. Spaces around it are removed.
            Required for a direct segment, refused for a shared one. At most 200 characters.
        is_shared (bool | Unset): Whether it is a shared segment: a pool of cost that is split across direct segments
            and names no team, product or cost center. Left out, it is `false`, which creates a direct segment. Default:
            False.
        split (None | SegmentSplitRequest | Unset): How a shared segment's pool is split across direct segments. Left
            out, it is split by their direct cost (`proportional`). Refused for a direct segment.
        anomaly_channel_ids (list[str] | None | Unset): The notification channels that hear of anomalies in the segment,
            beside the workspace's own. When it names none, those of its team stand in. At most 20.
    """

    workspace_id: str
    team_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    product: None | str | Unset = UNSET
    cost_center: None | str | Unset = UNSET
    is_shared: bool | Unset = False
    split: None | SegmentSplitRequest | Unset = UNSET
    anomaly_channel_ids: list[str] | None | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.segment_split_request import SegmentSplitRequest

        workspace_id = self.workspace_id

        team_id: None | str | Unset
        if isinstance(self.team_id, Unset):
            team_id = UNSET
        else:
            team_id = self.team_id

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        product: None | str | Unset
        if isinstance(self.product, Unset):
            product = UNSET
        else:
            product = self.product

        cost_center: None | str | Unset
        if isinstance(self.cost_center, Unset):
            cost_center = UNSET
        else:
            cost_center = self.cost_center

        is_shared = self.is_shared

        split: dict[str, Any] | None | Unset
        if isinstance(self.split, Unset):
            split = UNSET
        elif isinstance(self.split, (SegmentSplitRequest, Mapping)):
            split = sent_object("split", self.split)

        else:
            split = self.split

        anomaly_channel_ids: list[str] | None | Unset
        if isinstance(self.anomaly_channel_ids, Unset):
            anomaly_channel_ids = UNSET
        elif isinstance(self.anomaly_channel_ids, list):
            anomaly_channel_ids = self.anomaly_channel_ids

        else:
            anomaly_channel_ids = self.anomaly_channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "workspaceId": workspace_id,
            }
        )
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if name is not UNSET:
            field_dict["name"] = name
        if product is not UNSET:
            field_dict["product"] = product
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if is_shared is not UNSET:
            field_dict["isShared"] = is_shared
        if split is not UNSET:
            field_dict["split"] = split
        if anomaly_channel_ids is not UNSET:
            field_dict["anomalyChannelIds"] = anomaly_channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_request import SegmentSplitRequest

        d = dict(src_dict)
        workspace_id = d.pop("workspaceId")

        def _parse_team_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        team_id = _parse_team_id(d.pop("teamId", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_product(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product = _parse_product(d.pop("product", UNSET))

        def _parse_cost_center(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cost_center = _parse_cost_center(d.pop("costCenter", UNSET))

        is_shared = d.pop("isShared", UNSET)

        def _parse_split(data: object) -> None | SegmentSplitRequest | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                split_type_0 = SegmentSplitRequest.from_dict(data)

                return split_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SegmentSplitRequest | Unset, data)

        split = _parse_split(d.pop("split", UNSET))

        def _parse_anomaly_channel_ids(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                anomaly_channel_ids_type_0 = cast(list[str], data)

                return anomaly_channel_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        anomaly_channel_ids = _parse_anomaly_channel_ids(
            d.pop("anomalyChannelIds", UNSET)
        )

        create_segment_request = cls(
            workspace_id=workspace_id,
            team_id=team_id,
            name=name,
            product=product,
            cost_center=cost_center,
            is_shared=is_shared,
            split=split,
            anomaly_channel_ids=anomaly_channel_ids,
        )

        return create_segment_request
