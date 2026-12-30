from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, Self, TypeVar, cast

from attrs import define as _attrs_define

from .._values import sent_object
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.segment_split_request import SegmentSplitRequest


T = TypeVar("T", bound="UpdateSegmentRequest")


@_attrs_define
class UpdateSegmentRequest:
    """
    Attributes:
        team_id (None | str | Unset): The team that owns the segment, in place of its `name`. A direct segment always
            has one of the two, so null for a segment with a team is taken only beside a `name`. Left out, it stays as it
            is. Refused for a shared segment, whose null is taken.
        name (None | str | Unset): The segment's name: a shared segment's own, or the owner of a direct one that is not
            a team in Costnative, in place of its `team_id`. No other shared segment of the workspace can have a shared
            one's name, whatever its case. Spaces around it are removed. Null is taken for a segment without a name, and for
            another only beside a `team_id`. Left out, it stays as it is. At most 200 characters.
        product (None | str | Unset): The product the segment's cost is for. Spaces around it are removed. Left out, it
            stays as it is. Refused for a shared segment, whose null is taken. At most 200 characters.
        cost_center (None | str | Unset): The cost center the segment's cost is booked to. Spaces around it are removed.
            Left out, it stays as it is. Refused for a shared segment, whose null is taken. At most 200 characters.
        split (None | SegmentSplitRequest | Unset): How a shared segment's pool is split across direct segments, for
            past months too. It is replaced whole, since its fields depend on each other, so send all of it. The method
            `proportional` is the default split. Left out, it stays as it is. Refused for a direct segment, whose null is
            taken.
        anomaly_channel_ids (list[str] | Unset): The notification channels that hear of anomalies in the segment, beside
            the workspace's own. When it names none, those of its team stand in. An empty list removes them all. Left out,
            they stay as they are. At most 20.
    """

    team_id: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    product: None | str | Unset = UNSET
    cost_center: None | str | Unset = UNSET
    split: None | SegmentSplitRequest | Unset = UNSET
    anomaly_channel_ids: list[str] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        from ..models.segment_split_request import SegmentSplitRequest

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

        split: dict[str, Any] | None | Unset
        if isinstance(self.split, Unset):
            split = UNSET
        elif isinstance(self.split, (SegmentSplitRequest, Mapping)):
            split = sent_object("split", self.split)

        else:
            split = self.split

        anomaly_channel_ids: list[str] | Unset = UNSET
        if not isinstance(self.anomaly_channel_ids, Unset):
            anomaly_channel_ids = self.anomaly_channel_ids

        field_dict: dict[str, Any] = {}

        field_dict.update({})
        if team_id is not UNSET:
            field_dict["teamId"] = team_id
        if name is not UNSET:
            field_dict["name"] = name
        if product is not UNSET:
            field_dict["product"] = product
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if split is not UNSET:
            field_dict["split"] = split
        if anomaly_channel_ids is not UNSET:
            field_dict["anomalyChannelIds"] = anomaly_channel_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.segment_split_request import SegmentSplitRequest

        d = dict(src_dict)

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

        anomaly_channel_ids = cast(list[str], d.pop("anomalyChannelIds", UNSET))

        update_segment_request = cls(
            team_id=team_id,
            name=name,
            product=product,
            cost_center=cost_center,
            split=split,
            anomaly_channel_ids=anomaly_channel_ids,
        )

        return update_segment_request
