"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from ..models.data_processing_agreement_status import DataProcessingAgreementStatus

_GET: Operation[DataProcessingAgreementStatus] = Operation(
    "data_processing_agreement.get",
    "GET",
    "/v1/data-processing-agreement",
    {200: DataProcessingAgreementStatus.from_dict},
)


class DataProcessingAgreementResource(Resource):
    """The operations of ``client.data_processing_agreement``."""

    def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> DataProcessingAgreementStatus:
        """Get data processing agreement status.

        Returns whether the organization's plan comes with a signed data processing agreement, and whether one
        is in force. A missing agreement does not pause cost collection. Read-only: the agreement is signed
        outside the product and recorded by Costnative. Needs an organization token with `viewOrganization`.

        It sends `GET /v1/data-processing-agreement`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(_GET, timeout=timeout, response_info=response_info)


class AsyncDataProcessingAgreementResource(AsyncResource):
    """The operations of ``client.data_processing_agreement``."""

    async def get(
        self, *, timeout: float | None = None, response_info: ResponseInfo | None = None
    ) -> DataProcessingAgreementStatus:
        """Get data processing agreement status.

        Returns whether the organization's plan comes with a signed data processing agreement, and whether one
        is in force. A missing agreement does not pause cost collection. Read-only: the agreement is signed
        outside the product and recorded by Costnative. Needs an organization token with `viewOrganization`.

        It sends `GET /v1/data-processing-agreement`.

        Args:
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, timeout=timeout, response_info=response_info
        )
