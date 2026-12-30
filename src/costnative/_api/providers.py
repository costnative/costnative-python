"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from ..models.provider import Provider
from ..models.provider_key import ProviderKey
from ..models.provider_page import ProviderPage
from ..models.provider_trust_identity import ProviderTrustIdentity
from ..types import UNSET, Unset

_GET_TRUST_IDENTITY: Operation[ProviderTrustIdentity] = Operation(
    "providers.get_trust_identity",
    "GET",
    "/v1/providers/{provider}/trust-identity",
    {200: ProviderTrustIdentity.from_dict},
)
_LIST: Operation[ProviderPage] = Operation(
    "providers.list",
    "GET",
    "/v1/providers",
    {200: ProviderPage.from_dict},
    largest_page=100,
)
_PROVISION_TRUST_IDENTITY: Operation[ProviderTrustIdentity] = Operation(
    "providers.provision_trust_identity",
    "PUT",
    "/v1/providers/{provider}/trust-identity",
    {200: ProviderTrustIdentity.from_dict, 201: ProviderTrustIdentity.from_dict},
)


class ProvidersResource(Resource):
    """The operations of ``client.providers``."""

    def get_trust_identity(
        self,
        provider: ProviderKey | str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ProviderTrustIdentity:
        """Get provider trust identity.

        Returns whom your account at the provider trusts, or shares its data with, before it is connected.
        AWS: the principal and the external ID your IAM role names, for accounts of the commercial partition
        (aws). A provider that takes a federated credential: the issuer, subject and audience. A Google
        source: the service account to share it with. Until the identity was created, the answer is 404
        not_found, whose errors[0] is not_provisioned, and PUT creates it. AWS needs no PUT. A provider
        without one answers 404 not_found, whose errors[0] is no_trust_identity. Needs an organization token
        with `manageConnections`.

        It sends `GET /v1/providers/{provider}/trust-identity`.

        Args:
            provider: The provider, by its key, such as `aws`, `gcp` or `azure`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_TRUST_IDENTITY,
            ids=(provider,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Provider, ProviderPage]:
        """List providers.

        Lists the providers Costnative knows, with the ways each signs in and the credentials and settings a
        connection takes: which are needed and when, which are secret, and the values one is limited to. The
        type of each says whether it can be connected. One not yet offered to your organization is left out.
        The order is the same for every organization and has no meaning. Needs any valid token.

        It sends `GET /v1/providers`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    def provision_trust_identity(
        self,
        provider: ProviderKey | str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ProviderTrustIdentity:
        """Provision provider trust identity.

        Creates the identity your account at the provider trusts, or shares its data with, when your
        organization has none, and returns it: 201 when it was created, 200 when your organization had it. One
        identity serves every provider but AWS, so a second provider answers 200. The same request again
        returns the same identity. Enter its values at the provider, then create the connection: one with
        `authenticationMethod` set to `federated` stores no secret. AWS has nothing to create, so the answer
        is what GET returns, with 200. A provider without a trust identity answers 404 not_found, whose
        errors[0] is no_trust_identity. An organization may send 10 of these requests a minute, and setting up
        a connection in the console counts toward them; the next is 429. Needs an organization token with
        `manageConnections`.

        It sends `PUT /v1/providers/{provider}/trust-identity`.

        Args:
            provider: The provider, by its key, such as `aws`, `gcp` or `azure`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _PROVISION_TRUST_IDENTITY,
            ids=(provider,),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncProvidersResource(AsyncResource):
    """The operations of ``client.providers``."""

    async def get_trust_identity(
        self,
        provider: ProviderKey | str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ProviderTrustIdentity:
        """Get provider trust identity.

        Returns whom your account at the provider trusts, or shares its data with, before it is connected.
        AWS: the principal and the external ID your IAM role names, for accounts of the commercial partition
        (aws). A provider that takes a federated credential: the issuer, subject and audience. A Google
        source: the service account to share it with. Until the identity was created, the answer is 404
        not_found, whose errors[0] is not_provisioned, and PUT creates it. AWS needs no PUT. A provider
        without one answers 404 not_found, whose errors[0] is no_trust_identity. Needs an organization token
        with `manageConnections`.

        It sends `GET /v1/providers/{provider}/trust-identity`.

        Args:
            provider: The provider, by its key, such as `aws`, `gcp` or `azure`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_TRUST_IDENTITY,
            ids=(provider,),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Provider, ProviderPage]:
        """List providers.

        Lists the providers Costnative knows, with the ways each signs in and the credentials and settings a
        connection takes: which are needed and when, which are secret, and the values one is limited to. The
        type of each says whether it can be connected. One not yet offered to your organization is left out.
        The order is the same for every organization and has no meaning. Needs any valid token.

        It sends `GET /v1/providers`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(_LIST, {"page": page, "limit": limit}, (), timeout),
        )

    async def provision_trust_identity(
        self,
        provider: ProviderKey | str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ProviderTrustIdentity:
        """Provision provider trust identity.

        Creates the identity your account at the provider trusts, or shares its data with, when your
        organization has none, and returns it: 201 when it was created, 200 when your organization had it. One
        identity serves every provider but AWS, so a second provider answers 200. The same request again
        returns the same identity. Enter its values at the provider, then create the connection: one with
        `authenticationMethod` set to `federated` stores no secret. AWS has nothing to create, so the answer
        is what GET returns, with 200. A provider without a trust identity answers 404 not_found, whose
        errors[0] is no_trust_identity. An organization may send 10 of these requests a minute, and setting up
        a connection in the console counts toward them; the next is 429. Needs an organization token with
        `manageConnections`.

        It sends `PUT /v1/providers/{provider}/trust-identity`.

        Args:
            provider: The provider, by its key, such as `aws`, `gcp` or `azure`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _PROVISION_TRUST_IDENTITY,
            ids=(provider,),
            timeout=timeout,
            response_info=response_info,
        )
