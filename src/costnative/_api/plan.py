"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from ..models.organization_plan import OrganizationPlan

_GET: Operation[OrganizationPlan] = Operation(
    "plan.get", "GET", "/v1/plan", {200: OrganizationPlan.from_dict}
)


class PlanResource(Resource):
    """The operations of ``client.plan``."""

    def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> OrganizationPlan:
        """Get plan.

        Returns the organization's plan, every limit it has, the limits agreed for the organization alone, and
        the published plans to compare with, so you can see what the next one allows. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/plan`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(_GET, timeout=timeout, response_info=response_info)


class AsyncPlanResource(AsyncResource):
    """The operations of ``client.plan``."""

    async def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> OrganizationPlan:
        """Get plan.

        Returns the organization's plan, every limit it has, the limits agreed for the organization alone, and
        the published plans to compare with, so you can see what the next one allows. Needs an organization
        token with `viewOrganization`.

        It sends `GET /v1/plan`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, timeout=timeout, response_info=response_info
        )
