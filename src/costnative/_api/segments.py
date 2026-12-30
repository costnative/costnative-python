"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.create_segment_request import CreateSegmentRequest
from ..models.segment import Segment
from ..models.segment_page import SegmentPage
from ..models.segment_split_request import SegmentSplitRequest
from ..models.update_segment_request import UpdateSegmentRequest
from ..types import UNSET, Unset

_CREATE: Operation[Segment] = Operation(
    "segments.create",
    "POST",
    "/v1/segments",
    {201: Segment.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "segments.delete", "DELETE", "/v1/segments/{segmentId}", {}
)
_GET: Operation[Segment] = Operation(
    "segments.get",
    "GET",
    "/v1/segments/{segmentId}",
    {200: Segment.from_dict},
    versioned=True,
)
_LIST: Operation[SegmentPage] = Operation(
    "segments.list",
    "GET",
    "/v1/segments",
    {200: SegmentPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[Segment] = Operation(
    "segments.update",
    "PATCH",
    "/v1/segments/{segmentId}",
    {200: Segment.from_dict},
    versioned=True,
)


class SegmentsResource(Resource):
    """The operations of ``client.segments``."""

    def create(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        team_id: None | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        product: None | str | Unset = UNSET,
        cost_center: None | str | Unset = UNSET,
        is_shared: bool | Unset = UNSET,
        split: None | SegmentSplitRequest | Mapping[str, Any] | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Create a segment.

        Creates a direct segment, which a team in Costnative or a name owns, or a shared one, whose cost is
        split across direct segments. The body names exactly one of `name` and `team_id`. Refused with 409
        conflict when the workspace has a segment with the same owner, product and cost center, or a shared
        one with the same name. Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/segments`.

        Args:
            workspace_id: The workspace to create the segment in. Left out, it is the client's `workspace_id`.
            team_id: The team that owns the segment. A segment names exactly one of this and `name`. Refused
                for a shared segment.
            name: The segment's name: a shared segment's own, or the owner of a direct one that is not a team
                in Costnative. A segment names exactly one of this and `team_id`. No other shared segment of
                the workspace can have a shared one's name, whatever its case. Spaces around it are removed.
                At most 200 characters.
            product: The product the segment's cost is for. Spaces around it are removed. Required for a
                direct segment, refused for a shared one. At most 200 characters.
            cost_center: The cost center the segment's cost is booked to. Spaces around it are removed.
                Required for a direct segment, refused for a shared one. At most 200 characters.
            is_shared: Whether it is a shared segment: a pool of cost that is split across direct segments and
                names no team, product or cost center. Left out, it is `false`, which creates a direct
                segment.
            split: How a shared segment's pool is split across direct segments. Left out, it is split by their
                direct cost (`proportional`). Refused for a direct segment.
            anomaly_channel_ids: The notification channels that hear of anomalies in the segment, beside the
                workspace's own. When it names none, those of its team stand in. At most 20.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateSegmentRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                team_id=team_id,
                name=name,
                product=product,
                cost_center=cost_center,
                is_shared=is_shared,
                split=split,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        segment_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete a segment.

        Refused with 409 in_use while any rule still assigns cost to it, any budget measures it, a shared
        segment's split names it, or an allocation rule, cost report, dashboard, budget, cost alert, report
        schedule, saved filter or calculation filters to it. Needs a token with `manageCostAllocation` on the
        workspace.

        It sends `DELETE /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(segment_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        segment_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Get a segment.

        Returns one segment, a shared one with its split, as the list of segments answers it. Needs a token
        with `viewCostAllocation` on the workspace.

        It sends `GET /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(segment_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Segment, SegmentPage]:
        """List segments.

        Returns the segments cost can be assigned to in a workspace, paged: the direct ones by product and
        cost center, then the shared ones. Needs a token with `viewCostAllocation` on the workspace.

        It sends `GET /v1/segments`.

        Args:
            workspace_id: The workspace whose segments are listed. Left out, it is the client's
                `workspace_id`.
            search: Lists only the items whose name, team, product and cost center holds every word of the
                search, in any order, case ignored. A blank search lists every item; one longer than 200
                characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        segment_id: str,
        *,
        team_id: None | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        product: None | str | Unset = UNSET,
        cost_center: None | str | Unset = UNSET,
        split: None | SegmentSplitRequest | Mapping[str, Any] | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Update segment.

        Changes the fields the body names, and a field left out keeps its value. Either kind of segment takes
        a name and anomaly channels, a direct one a team, a product and a cost center, and a shared one a
        split, which is replaced whole. A team takes the place of a direct segment's name and a name that of
        its team, so send one of them. Null is taken for a field the segment has no value in, which changes
        nothing, and for a team or a name beside the other. Needs a token with `manageCostAllocation` on the
        workspace.

        It sends `PATCH /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            team_id: The team that owns the segment, in place of its `name`. A direct segment always has one
                of the two, so null for a segment with a team is taken only beside a `name`. Left out, it
                stays as it is. Refused for a shared segment, whose null is taken.
            name: The segment's name: a shared segment's own, or the owner of a direct one that is not a team
                in Costnative, in place of its `team_id`. No other shared segment of the workspace can have a
                shared one's name, whatever its case. Spaces around it are removed. Null is taken for a
                segment without a name, and for another only beside a `team_id`. Left out, it stays as it is.
                At most 200 characters.
            product: The product the segment's cost is for. Spaces around it are removed. Left out, it stays
                as it is. Refused for a shared segment, whose null is taken. At most 200 characters.
            cost_center: The cost center the segment's cost is booked to. Spaces around it are removed. Left
                out, it stays as it is. Refused for a shared segment, whose null is taken. At most 200
                characters.
            split: How a shared segment's pool is split across direct segments, for past months too. It is
                replaced whole, since its fields depend on each other, so send all of it. The method
                `proportional` is the default split. Left out, it stays as it is. Refused for a direct
                segment, whose null is taken.
            anomaly_channel_ids: The notification channels that hear of anomalies in the segment, beside the
                workspace's own. When it names none, those of its team stand in. An empty list removes them
                all. Left out, they stay as they are. At most 20.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(segment_id,),
            json=UpdateSegmentRequest(
                team_id=team_id,
                name=name,
                product=product,
                cost_center=cost_center,
                split=split,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncSegmentsResource(AsyncResource):
    """The operations of ``client.segments``."""

    async def create(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        team_id: None | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        product: None | str | Unset = UNSET,
        cost_center: None | str | Unset = UNSET,
        is_shared: bool | Unset = UNSET,
        split: None | SegmentSplitRequest | Mapping[str, Any] | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | None | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Create a segment.

        Creates a direct segment, which a team in Costnative or a name owns, or a shared one, whose cost is
        split across direct segments. The body names exactly one of `name` and `team_id`. Refused with 409
        conflict when the workspace has a segment with the same owner, product and cost center, or a shared
        one with the same name. Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/segments`.

        Args:
            workspace_id: The workspace to create the segment in. Left out, it is the client's `workspace_id`.
            team_id: The team that owns the segment. A segment names exactly one of this and `name`. Refused
                for a shared segment.
            name: The segment's name: a shared segment's own, or the owner of a direct one that is not a team
                in Costnative. A segment names exactly one of this and `team_id`. No other shared segment of
                the workspace can have a shared one's name, whatever its case. Spaces around it are removed.
                At most 200 characters.
            product: The product the segment's cost is for. Spaces around it are removed. Required for a
                direct segment, refused for a shared one. At most 200 characters.
            cost_center: The cost center the segment's cost is booked to. Spaces around it are removed.
                Required for a direct segment, refused for a shared one. At most 200 characters.
            is_shared: Whether it is a shared segment: a pool of cost that is split across direct segments and
                names no team, product or cost center. Left out, it is `false`, which creates a direct
                segment.
            split: How a shared segment's pool is split across direct segments. Left out, it is split by their
                direct cost (`proportional`). Refused for a direct segment.
            anomaly_channel_ids: The notification channels that hear of anomalies in the segment, beside the
                workspace's own. When it names none, those of its team stand in. At most 20.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateSegmentRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                team_id=team_id,
                name=name,
                product=product,
                cost_center=cost_center,
                is_shared=is_shared,
                split=split,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        segment_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete a segment.

        Refused with 409 in_use while any rule still assigns cost to it, any budget measures it, a shared
        segment's split names it, or an allocation rule, cost report, dashboard, budget, cost alert, report
        schedule, saved filter or calculation filters to it. Needs a token with `manageCostAllocation` on the
        workspace.

        It sends `DELETE /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(segment_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        segment_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Get a segment.

        Returns one segment, a shared one with its split, as the list of segments answers it. Needs a token
        with `viewCostAllocation` on the workspace.

        It sends `GET /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(segment_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Segment, SegmentPage]:
        """List segments.

        Returns the segments cost can be assigned to in a workspace, paged: the direct ones by product and
        cost center, then the shared ones. Needs a token with `viewCostAllocation` on the workspace.

        It sends `GET /v1/segments`.

        Args:
            workspace_id: The workspace whose segments are listed. Left out, it is the client's
                `workspace_id`.
            search: Lists only the items whose name, team, product and cost center holds every word of the
                search, in any order, case ignored. A blank search lists every item; one longer than 200
                characters is refused.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST,
                {
                    "workspaceId": self._client._needed_workspace(workspace_id),
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        segment_id: str,
        *,
        team_id: None | str | Unset = UNSET,
        name: None | str | Unset = UNSET,
        product: None | str | Unset = UNSET,
        cost_center: None | str | Unset = UNSET,
        split: None | SegmentSplitRequest | Mapping[str, Any] | Unset = UNSET,
        anomaly_channel_ids: builtins.list[str] | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Segment:
        """Update segment.

        Changes the fields the body names, and a field left out keeps its value. Either kind of segment takes
        a name and anomaly channels, a direct one a team, a product and a cost center, and a shared one a
        split, which is replaced whole. A team takes the place of a direct segment's name and a name that of
        its team, so send one of them. Null is taken for a field the segment has no value in, which changes
        nothing, and for a team or a name beside the other. Needs a token with `manageCostAllocation` on the
        workspace.

        It sends `PATCH /v1/segments/{segmentId}`.

        Args:
            segment_id: The segment's ID.
            team_id: The team that owns the segment, in place of its `name`. A direct segment always has one
                of the two, so null for a segment with a team is taken only beside a `name`. Left out, it
                stays as it is. Refused for a shared segment, whose null is taken.
            name: The segment's name: a shared segment's own, or the owner of a direct one that is not a team
                in Costnative, in place of its `team_id`. No other shared segment of the workspace can have a
                shared one's name, whatever its case. Spaces around it are removed. Null is taken for a
                segment without a name, and for another only beside a `team_id`. Left out, it stays as it is.
                At most 200 characters.
            product: The product the segment's cost is for. Spaces around it are removed. Left out, it stays
                as it is. Refused for a shared segment, whose null is taken. At most 200 characters.
            cost_center: The cost center the segment's cost is booked to. Spaces around it are removed. Left
                out, it stays as it is. Refused for a shared segment, whose null is taken. At most 200
                characters.
            split: How a shared segment's pool is split across direct segments, for past months too. It is
                replaced whole, since its fields depend on each other, so send all of it. The method
                `proportional` is the default split. Left out, it stays as it is. Refused for a direct
                segment, whose null is taken.
            anomaly_channel_ids: The notification channels that hear of anomalies in the segment, beside the
                workspace's own. When it names none, those of its team stand in. An empty list removes them
                all. Left out, they stay as they are. At most 20.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(segment_id,),
            json=UpdateSegmentRequest(
                team_id=team_id,
                name=name,
                product=product,
                cost_center=cost_center,
                split=split,
                anomaly_channel_ids=anomaly_channel_ids,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
