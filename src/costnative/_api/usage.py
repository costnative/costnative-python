"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from ..models.usage import Usage

_GET: Operation[Usage] = Operation(
    "usage.get", "GET", "/v1/usage", {200: Usage.from_dict}
)


class UsageResource(Resource):
    """The operations of ``client.usage``."""

    def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> Usage:
        """Get usage.

        Returns what the organization used this month, by the numbers its limits are held against, so a script
        can see how much is left before a request is refused. `tracked_spend`, `average_tracked_spend` and
        each history month's `tracked_spend` are null unless the token reads costs across the whole
        organization: an organization token issued `viewCosts` by a current Owner, or one the organization
        owns. The counts, the currency and `spend_plan_code` stay readable to every token. A null
        `average_tracked_spend` beside a non-null `tracked_spend` means the average is not measured yet. Needs
        an organization token with `viewOrganization`.

        It sends `GET /v1/usage`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(_GET, timeout=timeout, response_info=response_info)


class AsyncUsageResource(AsyncResource):
    """The operations of ``client.usage``."""

    async def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> Usage:
        """Get usage.

        Returns what the organization used this month, by the numbers its limits are held against, so a script
        can see how much is left before a request is refused. `tracked_spend`, `average_tracked_spend` and
        each history month's `tracked_spend` are null unless the token reads costs across the whole
        organization: an organization token issued `viewCosts` by a current Owner, or one the organization
        owns. The counts, the currency and `spend_plan_code` stay readable to every token. A null
        `average_tracked_spend` beside a non-null `tracked_spend` means the average is not measured yet. Needs
        an organization token with `viewOrganization`.

        It sends `GET /v1/usage`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, timeout=timeout, response_info=response_info
        )
