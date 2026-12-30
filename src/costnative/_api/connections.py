"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import Upload, as_list, upload_files
from ..models.collection_status import CollectionStatus
from ..models.collection_status_summary import CollectionStatusSummary
from ..models.collection_status_summary_page import CollectionStatusSummaryPage
from ..models.connection import Connection
from ..models.connection_authentication_method import ConnectionAuthenticationMethod
from ..models.connection_page import ConnectionPage
from ..models.connection_sync import ConnectionSync
from ..models.connection_sync_page import ConnectionSyncPage
from ..models.connection_test import ConnectionTest
from ..models.cost_entry import CostEntry
from ..models.create_connection_request import CreateConnectionRequest
from ..models.custom_cost_submission import CustomCostSubmission
from ..models.custom_cost_upload import CustomCostUpload
from ..models.custom_cost_upload_page import CustomCostUploadPage
from ..models.custom_provider_setup_request import CustomProviderSetupRequest
from ..models.provider_category import ProviderCategory
from ..models.provider_key import ProviderKey
from ..models.submit_custom_costs_request import SubmitCustomCostsRequest
from ..models.sync_connection_request import SyncConnectionRequest
from ..models.update_connection_request import UpdateConnectionRequest
from ..models.upload_custom_costs_request import UploadCustomCostsRequest
from ..types import UNSET, Unset

_CREATE: Operation[Connection] = Operation(
    "connections.create",
    "POST",
    "/v1/connections",
    {201: Connection.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "connections.delete", "DELETE", "/v1/connections/{connectionId}", {}
)
_DELETE_CUSTOM_COST_UPLOAD: Operation[None] = Operation(
    "connections.delete_custom_cost_upload",
    "DELETE",
    "/v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}",
    {},
)
_GET: Operation[Connection] = Operation(
    "connections.get",
    "GET",
    "/v1/connections/{connectionId}",
    {200: Connection.from_dict},
    versioned=True,
)
_GET_COLLECTION_STATUS: Operation[CollectionStatus] = Operation(
    "connections.get_collection_status",
    "GET",
    "/v1/connections/{connectionId}/collection-status",
    {200: CollectionStatus.from_dict},
)
_GET_CUSTOM_COST_UPLOAD: Operation[CustomCostUpload] = Operation(
    "connections.get_custom_cost_upload",
    "GET",
    "/v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}",
    {200: CustomCostUpload.from_dict},
)
_LIST: Operation[ConnectionPage] = Operation(
    "connections.list",
    "GET",
    "/v1/connections",
    {200: ConnectionPage.from_dict},
    largest_page=100,
)
_LIST_COLLECTION_STATUS: Operation[CollectionStatusSummaryPage] = Operation(
    "connections.list_collection_status",
    "GET",
    "/v1/connections/collection-status",
    {200: CollectionStatusSummaryPage.from_dict},
    largest_page=100,
)
_LIST_CUSTOM_COST_UPLOADS: Operation[CustomCostUploadPage] = Operation(
    "connections.list_custom_cost_uploads",
    "GET",
    "/v1/connections/{connectionId}/custom-cost-uploads",
    {200: CustomCostUploadPage.from_dict},
    largest_page=100,
)
_LIST_SYNCS: Operation[ConnectionSyncPage] = Operation(
    "connections.list_syncs",
    "GET",
    "/v1/connections/{connectionId}/syncs",
    {200: ConnectionSyncPage.from_dict},
    largest_page=100,
)
_SUBMIT_CUSTOM_COSTS: Operation[CustomCostSubmission] = Operation(
    "connections.submit_custom_costs",
    "POST",
    "/v1/connections/{connectionId}/custom-costs",
    {200: CustomCostSubmission.from_dict},
    idempotent=True,
)
_SYNC: Operation[ConnectionSync] = Operation(
    "connections.sync",
    "POST",
    "/v1/connections/{connectionId}/syncs",
    {202: ConnectionSync.from_dict},
)
_TEST: Operation[ConnectionTest] = Operation(
    "connections.test",
    "POST",
    "/v1/connections/{connectionId}/test",
    {200: ConnectionTest.from_dict},
)
_UPDATE: Operation[Connection] = Operation(
    "connections.update",
    "PATCH",
    "/v1/connections/{connectionId}",
    {200: Connection.from_dict},
    versioned=True,
)
_UPLOAD_CUSTOM_COSTS: Operation[CustomCostUpload] = Operation(
    "connections.upload_custom_costs",
    "POST",
    "/v1/connections/{connectionId}/custom-cost-uploads",
    {200: CustomCostUpload.from_dict, 202: CustomCostUpload.from_dict},
)


class ConnectionsResource(Resource):
    """The operations of ``client.connections``."""

    def create(
        self,
        *,
        provider: ProviderKey | str,
        credentials: dict[str, str],
        name: None | str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET,
        settings: dict[str, str] | None | Unset = UNSET,
        custom_provider: CustomProviderSetupRequest
        | Mapping[str, Any]
        | None
        | Unset = UNSET,
        sync_interval_minutes: int | Unset = UNSET,
        is_automatic_sync_enabled: bool | Unset = UNSET,
        collect_hourly: bool | Unset = UNSET,
        repeats_connected_bill: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Create connection.

        Connects a new cloud provider, platform or custom source for cost monitoring. Needs an organization
        token with `manageConnections`.

        It sends `POST /v1/connections`.

        Args:
            provider: The provider to connect, by its key, such as `aws`. `custom` creates a custom provider,
                which takes your own cost.
            credentials: What Costnative signs in to the provider with, by the names the provider's
                `authenticationMethods` lists for the method. A name it does not list is refused with 400. No
                answer ever shows them. Empty for a custom provider, which takes none.
            name: The connection's name. Spaces around it are removed. Left out, it is the provider's name.
                Required for a custom provider. At most 255 characters.
            description: What the connection is for, in the words of whoever keeps it. At most 1000
                characters.
            account_id: The provider's own ID of the account, such as an Azure tenant ID. Where the
                credentials prove the account, they must prove this one. Left out, it is the one they prove.
                Metronome names no account and takes none. At most 255 characters.
            authentication_method: How the connection signs in: `federated`, where your account trusts
                Costnative and no secret is stored, or `providerDefault`, the provider's own way. The
                provider's `authenticationMethods` lists the ones it takes. Left out, it is `providerDefault`.
            settings: What the connection reads and how, by the names in the provider's `settingFields`. A
                name not listed there is refused with 400. An AWS connection that names an `export_bucket`
                without `export_prefix` or `export_name` stores the default of each, and answers with it.
            custom_provider: What the uploads of a custom provider hold and how they are read. Left out, it
                takes FOCUS CSV files. Refused with 400 for every other provider.
            sync_interval_minutes: How often the connection is collected on its own, in minutes. Some
                providers allow no less than several hours. Left out, it is `1440`, once a day. From 60 to
                10080.
            is_automatic_sync_enabled: Whether Costnative collects the connection on its own. Off, it is
                collected, and its credentials are checked, only on request, after a first import that always
                runs. Left out, it is `true`.
            collect_hourly: Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
                For AWS and Google Cloud only. Left out, it is `false`.
            repeats_connected_bill: Whether totals and tracked spend leave the connection's cost out unless a
                read names it, because another connection already brings the same bill. For LiteLLM only. Left
                out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateConnectionRequest(
                provider=provider,
                credentials=credentials,
                name=name,
                description=description,
                account_id=account_id,
                authentication_method=authentication_method,
                settings=settings,
                custom_provider=custom_provider,
                sync_interval_minutes=sync_interval_minutes,
                is_automatic_sync_enabled=is_automatic_sync_enabled,
                collect_hourly=collect_hourly,
                repeats_connected_bill=repeats_connected_bill,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        connection_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete connection.

        Removes a connection: its stored credentials are deleted, every workspace stops counting it at once,
        and the cost data it imported is then erased. Reports, budgets and alerts stay. This cannot be undone.
        Refused with 409 concurrency_conflict when another write to the connection overtook the delete. Needs
        an organization token with `manageConnections`.

        It sends `DELETE /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(connection_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def delete_custom_cost_upload(
        self,
        connection_id: str,
        custom_cost_upload_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete upload.

        Deletes an upload and removes the cost it still contributes. Days a later upload replaced keep that
        upload's cost. Needs an organization token with `manageConnections`.

        It sends `DELETE /v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}`.

        Args:
            connection_id: The connection's ID.
            custom_cost_upload_id: The custom cost upload's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE_CUSTOM_COST_UPLOAD,
            ids=(
                connection_id,
                custom_cost_upload_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Get connection.

        Returns one connection as the list of connections answers it. A connection the token may not read
        answers 404, as one that does not exist does. A workspace token gets no `ETag`, because it cannot
        change a connection. Needs a token with `viewConnections`; a workspace token reads one of its own
        workspace only.

        It sends `GET /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(connection_id,), timeout=timeout, response_info=response_info
        )

    def get_collection_status(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CollectionStatus:
        """Get connection collection status.

        Returns one connection's status with its months, newest first, back to the plan's history horizon:
        each month's rows, billed amount per currency, the latest restatement and the comparison with the
        provider's own total, and the days (or months) no committed collection covered. Missing means nothing
        was collected, not that the provider had no cost. Amounts are null, with amountsWithheldReason set,
        unless the token manages connections or reads the whole connection's cost; a connection without a
        provider total says so in providerTotal.status rather than showing 0. A connection without a
        collection status, as a Kubernetes cluster and a metric source have none, answers 404. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/collection-status`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_COLLECTION_STATUS,
            ids=(connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    def get_custom_cost_upload(
        self,
        connection_id: str,
        custom_cost_upload_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostUpload:
        """Get upload.

        Returns one upload with its status and, when rows were refused or left out, the first errors of its
        report. billedTotals and invoice are null unless the token has manageConnections, or viewCosts in
        workspaces that together read the whole connection. amountsWithheldReason is then partOfConnection.
        Needs an organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}`.

        Args:
            connection_id: The connection's ID.
            custom_cost_upload_id: The custom cost upload's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET_CUSTOM_COST_UPLOAD,
            ids=(
                connection_id,
                custom_cost_upload_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        categories: builtins.list[ProviderCategory | str] | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Connection, ConnectionPage]:
        """List connections.

        Returns the organization's connections, by name. Needs a token with `viewConnections`; a workspace
        token lists its own workspace only.

        It sends `GET /v1/connections`.

        Args:
            categories: Only the connections of these kinds of provider: `cloud`, `platform`, `saas` or
                `custom`. Repeat the parameter for several. Left out, those of every kind. At most 4 values.
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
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
                    "categories": categories,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_collection_status(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CollectionStatusSummary, CollectionStatusSummaryPage]:
        """List collection status.

        Returns every connection of the organization that brings in cost, by name, with how its cost arrives
        (cadence), when it last imported, the day its data covers through, when its next delivery is due and
        whether it is late. Once it is late, Costnative sends the notice "Connection out of date". One fed by
        uploads has no next delivery until its uploads have a rhythm, and one that is not collecting has none.
        Kubernetes clusters are not listed. Needs an organization token with `viewConnections`.

        It sends `GET /v1/connections/collection-status`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_COLLECTION_STATUS, {"page": page, "limit": limit}, (), timeout
            ),
        )

    def list_custom_cost_uploads(
        self,
        connection_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[CustomCostUpload, CustomCostUploadPage]:
        """List uploads.

        Returns a custom provider's uploads, newest first, each with the days it covers and what it billed.
        billedTotals and invoice are null unless the token has manageConnections, or viewCosts in workspaces
        that together read the whole connection. amountsWithheldReason is then partOfConnection. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/custom-cost-uploads`.

        Args:
            connection_id: The connection's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_CUSTOM_COST_UPLOADS,
                {"page": page, "limit": limit},
                (connection_id,),
                timeout,
            ),
        )

    def list_syncs(
        self,
        connection_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[ConnectionSync, ConnectionSyncPage]:
        """List connection syncs.

        Returns the connection's newest 100 syncs that have ended, newest first, paged. A sync with status
        partiallyCompleted published incomplete data: rejectedRowCount rows could not be imported. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/syncs`.

        Args:
            connection_id: The connection's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return Pages(
            self._client,
            self._client._paged(
                _LIST_SYNCS, {"page": page, "limit": limit}, (connection_id,), timeout
            ),
        )

    def submit_custom_costs(
        self,
        connection_id: str,
        *,
        costs: Sequence[CostEntry | Mapping[str, Any]],
        replace_lines: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostSubmission:
        """Submit costs batch.

        Submits a batch of cost records to a custom provider. A batch that another submission or upload for
        the same custom provider overtook while it ran answers 409 concurrency_conflict and commits nothing;
        send it again. Submitted costs count toward the organization's monthly volume, one row for each day a
        cost is spread over, and the batch is checked whole: one that would pass a monthly volume limit set
        for the organization commits nothing. Each entry becomes one daily record per day of its charge
        period; a request may become at most 7,500 records and, counting a spread entry once per day,
        10,000,000 bytes of entries, and is refused with 400 otherwise. Needs an organization token with
        `syncConnections` for every request, and `manageConnections` as well when it replaces lines
        (replaceLines: true), which removes their earlier days.

        It sends `POST /v1/connections/{connectionId}/custom-costs`.

        Args:
            connection_id: The connection's ID.
            costs: The cost entries to add or correct. At most 7500.
            replace_lines: Whether each `lineItemId` sent replaces everything that line held before, on every
                day. It also takes the right to manage connections (`manageConnections`). Left out, it is
                `false`, which adds and corrects lines and removes none.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SUBMIT_CUSTOM_COSTS,
            ids=(connection_id,),
            json=SubmitCustomCostsRequest(
                costs=as_list(costs), replace_lines=replace_lines
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def sync(
        self,
        connection_id: str,
        *,
        is_full_sync: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ConnectionSync:
        """Sync connection.

        Starts a collection of the connection's cost. With isFullSync it collects all the history your plan
        reaches back to. The answer is the sync as it was asked for: its `status` is `pending`, and it has no
        ID until it ends. The connection's `status` is `syncing` until then, and the ended sync is the first
        of its syncs. Needs an organization token with `syncConnections`.

        It sends `POST /v1/connections/{connectionId}/syncs`.

        Args:
            connection_id: The connection's ID.
            is_full_sync: Whether to collect all the history your plan reaches back to, as far as the provider
                still holds it, instead of the next days due. Left out, it is `false`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SYNC,
            ids=(connection_id,),
            json=SyncConnectionRequest(is_full_sync=is_full_sync).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def test(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ConnectionTest:
        """Test connection.

        Validates credentials and connectivity to the provider. A test whose provider's credentials or
        settings changed while it ran answers 409 concurrency_conflict and records nothing. A connection is
        tested at most once a minute with the same credentials and settings; a test sooner answers 429
        rate_limit_exceeded with Retry-After and asks the provider nothing. Needs an organization token with
        `manageConnections`.

        It sends `POST /v1/connections/{connectionId}/test`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _TEST, ids=(connection_id,), timeout=timeout, response_info=response_info
        )

    def update(
        self,
        connection_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET,
        credentials: dict[str, str] | Unset = UNSET,
        settings: dict[str, str] | None | Unset = UNSET,
        custom_provider: CustomProviderSetupRequest
        | Mapping[str, Any]
        | None
        | Unset = UNSET,
        sync_interval_minutes: int | Unset = UNSET,
        is_automatic_sync_enabled: bool | Unset = UNSET,
        collect_hourly: bool | Unset = UNSET,
        repeats_connected_bill: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Update connection.

        Changes the fields the body names, in place. A field left out keeps its value, a null description,
        accountId or settings removes it, and settings, credentials or customProvider replace what is stored
        whole. A change that another write to the connection overtook, or whose credentials or settings
        changed while the new credentials or export location were verified, answers 409 concurrency_conflict
        and changes nothing. No answer shows a connection's credentials. Needs an organization token with
        `manageConnections`.

        It sends `PATCH /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            name: The connection's name. A new name keeps its ID and its cost. Spaces around it are removed.
                Left out, it stays as it is. At most 255 characters.
            description: What the connection is for, in the words of whoever keeps it. Null removes it. Left
                out, it stays as it is. At most 1000 characters.
            account_id: The provider's own ID of the account, such as an Azure tenant ID. Where the
                credentials prove the account, only the one they prove is accepted. Metronome names no account
                and takes none. Null removes that of a custom provider, changes nothing where none is known,
                and is refused where the credentials proved one. Left out, it stays as it is. At most 255
                characters.
            authentication_method: How the connection signs in: `federated`, where your account trusts
                Costnative and no secret is stored, or `providerDefault`, the provider's own way. A change
                needs the `credentials` of the new way in the same request. Left out, it stays as it is.
            credentials: What Costnative signs in to the provider with, in place of all it signs in with now.
                They take the names a create takes for the connection's `authentication_method`, and any other
                is refused with 400. They are saved once the provider accepts them, and no answer ever shows
                them. A custom provider takes none. Left out, they stay as they are.
            settings: What the connection reads and how, in place of all its settings, so send them whole.
                Null or an empty object removes them all. Left out, they stay as they are. An AWS connection
                that keeps its `export_bucket` also keeps an `export_prefix` and `export_name` you do not
                send, and one that names another bucket stores their defaults.
            custom_provider: What the uploads of a custom provider hold and how they are read, in place of all
                of it, so send it whole. Null returns it to FOCUS CSV files. Left out, it stays as it is.
                Every other provider takes only null.
            sync_interval_minutes: How often the connection is collected on its own, in minutes. Some
                providers allow no less than several hours. Left out, it stays as it is. From 60 to 10080.
            is_automatic_sync_enabled: Whether Costnative collects the connection on its own. Off, it is
                collected only on request. Left out, it stays as it is.
            collect_hourly: Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
                Turned on, those days are filled from the data already collected. For AWS and Google Cloud
                only. Left out, it stays as it is.
            repeats_connected_bill: Whether totals and tracked spend leave the connection's cost out unless a
                read names it, because another connection already brings the same bill. For LiteLLM only. Left
                out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(connection_id,),
            json=UpdateConnectionRequest(
                name=name,
                description=description,
                account_id=account_id,
                authentication_method=authentication_method,
                credentials=credentials,
                settings=settings,
                custom_provider=custom_provider,
                sync_interval_minutes=sync_interval_minutes,
                is_automatic_sync_enabled=is_automatic_sync_enabled,
                collect_hourly=collect_hourly,
                repeats_connected_bill=repeats_connected_bill,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def upload_custom_costs(
        self,
        connection_id: str,
        *,
        files: Sequence[Upload],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostUpload:
        """Upload cost files.

        Uploads one run of a FOCUS cost export to a custom provider: every file of the run in a repeated
        multipart field `file`, each .csv or .csv.gz with the same header, up to 90 MB together. The upload is
        accepted as pending and processed in the background; if any row is invalid nothing is committed and
        the upload fails with its errors. A row that conflicts with another line, or whose day a later upload
        already replaced, is left out while the rest are saved, and the upload is then partiallyCompleted. A
        completed upload replaces the provider's cost for every day from its first charge to its last. Its
        rows count toward the organization's monthly volume, one row for each day a cost is spread over, and
        the upload is checked whole before any day is committed: one that would pass a monthly volume limit
        set for the organization, or is processed while cost collection is paused, fails and commits nothing.
        An organization has at most 5 uploads waiting or being processed at once, one deleted before it
        finished counting for 5 minutes after the delete; a further upload, or one sent once its custom
        connections have committed the day's cost records or bytes, is refused with 429 and nothing is stored.
        A provider created with `customProvider.uploadFormat` `eInvoice` takes one e-invoice per upload
        instead: an XRechnung, ZUGFeRD or Factur-X invoice of profile EN 16931 or above, as an .xml file or a
        PDF that embeds it, up to 20 MiB. It is read when it is received, and refused with its reason if it
        cannot be. Its lines become the cost; its VAT is shown in the upload's invoice and never counted. A
        provider collects one seller's invoices: the seller of its first. The identical invoice sent again
        answers 200 with its first upload, another document under the same number 409, and a corrected invoice
        (384) replaces the invoice it names, which must be an upload of the provider. One corrected invoice
        stands for an invoice: a second correction of it, or a document a correction replaced sent again, is
        refused with 422 naming the correction that stands, and a later change is a corrected invoice naming
        that one. An invoice that another connection of the organization already holds is refused with 422
        naming its upload. A Hetzner import, a provider created with `customProvider.uploadFormat`
        `hetznerStatement` and its `hetznerCustomerNumber`, takes one Hetzner usage statement per upload
        instead: the .csv file its detailed usage page downloads, up to 90 MB. It is read with the import's
        customer number when it is received, and refused naming the format if it is not a statement. Its lines
        are added as cost at their net amounts and change no other day. The same statement sent again answers
        200 with its first upload, and one sharing lines with another live statement upload of the import 409.
        A provider created with `customProvider.uploadFormat` `mappedCsv` takes cost CSVs in another layout,
        received as a FOCUS run is and read through the provider's `customProvider.columnMapping`, which names
        which column fills each cost field, the fixed values, the columns kept as tags, and the file's
        delimiter, decimal separator, date format and encoding (utf-8 or windows-1252). An upload to such a
        provider before it has a `columnMapping` is refused with 400 naming it. Each upload keeps the mapping
        it arrived with, so a later change to it applies from the next upload on. Needs an organization token
        with `manageConnections`.

        It sends `POST /v1/connections/{connectionId}/custom-cost-uploads`.

        Args:
            connection_id: The connection's ID.
            files: The files of one export run, each sent as a `file` part. Required. At most 50.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPLOAD_CUSTOM_COSTS,
            ids=(connection_id,),
            files=UploadCustomCostsRequest(file=upload_files(files)).to_multipart(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncConnectionsResource(AsyncResource):
    """The operations of ``client.connections``."""

    async def create(
        self,
        *,
        provider: ProviderKey | str,
        credentials: dict[str, str],
        name: None | str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET,
        settings: dict[str, str] | None | Unset = UNSET,
        custom_provider: CustomProviderSetupRequest
        | Mapping[str, Any]
        | None
        | Unset = UNSET,
        sync_interval_minutes: int | Unset = UNSET,
        is_automatic_sync_enabled: bool | Unset = UNSET,
        collect_hourly: bool | Unset = UNSET,
        repeats_connected_bill: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Create connection.

        Connects a new cloud provider, platform or custom source for cost monitoring. Needs an organization
        token with `manageConnections`.

        It sends `POST /v1/connections`.

        Args:
            provider: The provider to connect, by its key, such as `aws`. `custom` creates a custom provider,
                which takes your own cost.
            credentials: What Costnative signs in to the provider with, by the names the provider's
                `authenticationMethods` lists for the method. A name it does not list is refused with 400. No
                answer ever shows them. Empty for a custom provider, which takes none.
            name: The connection's name. Spaces around it are removed. Left out, it is the provider's name.
                Required for a custom provider. At most 255 characters.
            description: What the connection is for, in the words of whoever keeps it. At most 1000
                characters.
            account_id: The provider's own ID of the account, such as an Azure tenant ID. Where the
                credentials prove the account, they must prove this one. Left out, it is the one they prove.
                Metronome names no account and takes none. At most 255 characters.
            authentication_method: How the connection signs in: `federated`, where your account trusts
                Costnative and no secret is stored, or `providerDefault`, the provider's own way. The
                provider's `authenticationMethods` lists the ones it takes. Left out, it is `providerDefault`.
            settings: What the connection reads and how, by the names in the provider's `settingFields`. A
                name not listed there is refused with 400. An AWS connection that names an `export_bucket`
                without `export_prefix` or `export_name` stores the default of each, and answers with it.
            custom_provider: What the uploads of a custom provider hold and how they are read. Left out, it
                takes FOCUS CSV files. Refused with 400 for every other provider.
            sync_interval_minutes: How often the connection is collected on its own, in minutes. Some
                providers allow no less than several hours. Left out, it is `1440`, once a day. From 60 to
                10080.
            is_automatic_sync_enabled: Whether Costnative collects the connection on its own. Off, it is
                collected, and its credentials are checked, only on request, after a first import that always
                runs. Left out, it is `true`.
            collect_hourly: Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
                For AWS and Google Cloud only. Left out, it is `false`.
            repeats_connected_bill: Whether totals and tracked spend leave the connection's cost out unless a
                read names it, because another connection already brings the same bill. For LiteLLM only. Left
                out, it is `false`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateConnectionRequest(
                provider=provider,
                credentials=credentials,
                name=name,
                description=description,
                account_id=account_id,
                authentication_method=authentication_method,
                settings=settings,
                custom_provider=custom_provider,
                sync_interval_minutes=sync_interval_minutes,
                is_automatic_sync_enabled=is_automatic_sync_enabled,
                collect_hourly=collect_hourly,
                repeats_connected_bill=repeats_connected_bill,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        connection_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete connection.

        Removes a connection: its stored credentials are deleted, every workspace stops counting it at once,
        and the cost data it imported is then erased. Reports, budgets and alerts stay. This cannot be undone.
        Refused with 409 concurrency_conflict when another write to the connection overtook the delete. Needs
        an organization token with `manageConnections`.

        It sends `DELETE /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(connection_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete_custom_cost_upload(
        self,
        connection_id: str,
        custom_cost_upload_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete upload.

        Deletes an upload and removes the cost it still contributes. Days a later upload replaced keep that
        upload's cost. Needs an organization token with `manageConnections`.

        It sends `DELETE /v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}`.

        Args:
            connection_id: The connection's ID.
            custom_cost_upload_id: The custom cost upload's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE_CUSTOM_COST_UPLOAD,
            ids=(
                connection_id,
                custom_cost_upload_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Get connection.

        Returns one connection as the list of connections answers it. A connection the token may not read
        answers 404, as one that does not exist does. A workspace token gets no `ETag`, because it cannot
        change a connection. Needs a token with `viewConnections`; a workspace token reads one of its own
        workspace only.

        It sends `GET /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(connection_id,), timeout=timeout, response_info=response_info
        )

    async def get_collection_status(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CollectionStatus:
        """Get connection collection status.

        Returns one connection's status with its months, newest first, back to the plan's history horizon:
        each month's rows, billed amount per currency, the latest restatement and the comparison with the
        provider's own total, and the days (or months) no committed collection covered. Missing means nothing
        was collected, not that the provider had no cost. Amounts are null, with amountsWithheldReason set,
        unless the token manages connections or reads the whole connection's cost; a connection without a
        provider total says so in providerTotal.status rather than showing 0. A connection without a
        collection status, as a Kubernetes cluster and a metric source have none, answers 404. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/collection-status`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_COLLECTION_STATUS,
            ids=(connection_id,),
            timeout=timeout,
            response_info=response_info,
        )

    async def get_custom_cost_upload(
        self,
        connection_id: str,
        custom_cost_upload_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostUpload:
        """Get upload.

        Returns one upload with its status and, when rows were refused or left out, the first errors of its
        report. billedTotals and invoice are null unless the token has manageConnections, or viewCosts in
        workspaces that together read the whole connection. amountsWithheldReason is then partOfConnection.
        Needs an organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/custom-cost-uploads/{customCostUploadId}`.

        Args:
            connection_id: The connection's ID.
            custom_cost_upload_id: The custom cost upload's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET_CUSTOM_COST_UPLOAD,
            ids=(
                connection_id,
                custom_cost_upload_id,
            ),
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        categories: builtins.list[ProviderCategory | str] | None | Unset = UNSET,
        search: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Connection, ConnectionPage]:
        """List connections.

        Returns the organization's connections, by name. Needs a token with `viewConnections`; a workspace
        token lists its own workspace only.

        It sends `GET /v1/connections`.

        Args:
            categories: Only the connections of these kinds of provider: `cloud`, `platform`, `saas` or
                `custom`. Repeat the parameter for several. Left out, those of every kind. At most 4 values.
            search: Lists only the items whose name holds every word of the search, in any order, case
                ignored. A blank search lists every item; one longer than 200 characters is refused.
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
                    "categories": categories,
                    "search": search,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def list_collection_status(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CollectionStatusSummary, CollectionStatusSummaryPage]:
        """List collection status.

        Returns every connection of the organization that brings in cost, by name, with how its cost arrives
        (cadence), when it last imported, the day its data covers through, when its next delivery is due and
        whether it is late. Once it is late, Costnative sends the notice "Connection out of date". One fed by
        uploads has no next delivery until its uploads have a rhythm, and one that is not collecting has none.
        Kubernetes clusters are not listed. Needs an organization token with `viewConnections`.

        It sends `GET /v1/connections/collection-status`.

        Args:
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_COLLECTION_STATUS, {"page": page, "limit": limit}, (), timeout
            ),
        )

    def list_custom_cost_uploads(
        self,
        connection_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[CustomCostUpload, CustomCostUploadPage]:
        """List uploads.

        Returns a custom provider's uploads, newest first, each with the days it covers and what it billed.
        billedTotals and invoice are null unless the token has manageConnections, or viewCosts in workspaces
        that together read the whole connection. amountsWithheldReason is then partOfConnection. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/custom-cost-uploads`.

        Args:
            connection_id: The connection's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_CUSTOM_COST_UPLOADS,
                {"page": page, "limit": limit},
                (connection_id,),
                timeout,
            ),
        )

    def list_syncs(
        self,
        connection_id: str,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[ConnectionSync, ConnectionSyncPage]:
        """List connection syncs.

        Returns the connection's newest 100 syncs that have ended, newest first, paged. A sync with status
        partiallyCompleted published incomplete data: rejectedRowCount rows could not be imported. Needs an
        organization token with `viewConnections`.

        It sends `GET /v1/connections/{connectionId}/syncs`.

        Args:
            connection_id: The connection's ID.
            page: The page to return, counted from 1. A page below 1 is refused; one past the last returns no
                items.
            limit: Items per page, from 1 to 100. A value outside that range is refused.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
        """
        return AsyncPages(
            self._client,
            self._client._paged(
                _LIST_SYNCS, {"page": page, "limit": limit}, (connection_id,), timeout
            ),
        )

    async def submit_custom_costs(
        self,
        connection_id: str,
        *,
        costs: Sequence[CostEntry | Mapping[str, Any]],
        replace_lines: bool | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostSubmission:
        """Submit costs batch.

        Submits a batch of cost records to a custom provider. A batch that another submission or upload for
        the same custom provider overtook while it ran answers 409 concurrency_conflict and commits nothing;
        send it again. Submitted costs count toward the organization's monthly volume, one row for each day a
        cost is spread over, and the batch is checked whole: one that would pass a monthly volume limit set
        for the organization commits nothing. Each entry becomes one daily record per day of its charge
        period; a request may become at most 7,500 records and, counting a spread entry once per day,
        10,000,000 bytes of entries, and is refused with 400 otherwise. Needs an organization token with
        `syncConnections` for every request, and `manageConnections` as well when it replaces lines
        (replaceLines: true), which removes their earlier days.

        It sends `POST /v1/connections/{connectionId}/custom-costs`.

        Args:
            connection_id: The connection's ID.
            costs: The cost entries to add or correct. At most 7500.
            replace_lines: Whether each `lineItemId` sent replaces everything that line held before, on every
                day. It also takes the right to manage connections (`manageConnections`). Left out, it is
                `false`, which adds and corrects lines and removes none.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SUBMIT_CUSTOM_COSTS,
            ids=(connection_id,),
            json=SubmitCustomCostsRequest(
                costs=as_list(costs), replace_lines=replace_lines
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def sync(
        self,
        connection_id: str,
        *,
        is_full_sync: bool | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ConnectionSync:
        """Sync connection.

        Starts a collection of the connection's cost. With isFullSync it collects all the history your plan
        reaches back to. The answer is the sync as it was asked for: its `status` is `pending`, and it has no
        ID until it ends. The connection's `status` is `syncing` until then, and the ended sync is the first
        of its syncs. Needs an organization token with `syncConnections`.

        It sends `POST /v1/connections/{connectionId}/syncs`.

        Args:
            connection_id: The connection's ID.
            is_full_sync: Whether to collect all the history your plan reaches back to, as far as the provider
                still holds it, instead of the next days due. Left out, it is `false`.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SYNC,
            ids=(connection_id,),
            json=SyncConnectionRequest(is_full_sync=is_full_sync).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def test(
        self,
        connection_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ConnectionTest:
        """Test connection.

        Validates credentials and connectivity to the provider. A test whose provider's credentials or
        settings changed while it ran answers 409 concurrency_conflict and records nothing. A connection is
        tested at most once a minute with the same credentials and settings; a test sooner answers 429
        rate_limit_exceeded with Retry-After and asks the provider nothing. Needs an organization token with
        `manageConnections`.

        It sends `POST /v1/connections/{connectionId}/test`.

        Args:
            connection_id: The connection's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _TEST, ids=(connection_id,), timeout=timeout, response_info=response_info
        )

    async def update(
        self,
        connection_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        account_id: None | str | Unset = UNSET,
        authentication_method: ConnectionAuthenticationMethod | str | Unset = UNSET,
        credentials: dict[str, str] | Unset = UNSET,
        settings: dict[str, str] | None | Unset = UNSET,
        custom_provider: CustomProviderSetupRequest
        | Mapping[str, Any]
        | None
        | Unset = UNSET,
        sync_interval_minutes: int | Unset = UNSET,
        is_automatic_sync_enabled: bool | Unset = UNSET,
        collect_hourly: bool | Unset = UNSET,
        repeats_connected_bill: bool | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Connection:
        """Update connection.

        Changes the fields the body names, in place. A field left out keeps its value, a null description,
        accountId or settings removes it, and settings, credentials or customProvider replace what is stored
        whole. A change that another write to the connection overtook, or whose credentials or settings
        changed while the new credentials or export location were verified, answers 409 concurrency_conflict
        and changes nothing. No answer shows a connection's credentials. Needs an organization token with
        `manageConnections`.

        It sends `PATCH /v1/connections/{connectionId}`.

        Args:
            connection_id: The connection's ID.
            name: The connection's name. A new name keeps its ID and its cost. Spaces around it are removed.
                Left out, it stays as it is. At most 255 characters.
            description: What the connection is for, in the words of whoever keeps it. Null removes it. Left
                out, it stays as it is. At most 1000 characters.
            account_id: The provider's own ID of the account, such as an Azure tenant ID. Where the
                credentials prove the account, only the one they prove is accepted. Metronome names no account
                and takes none. Null removes that of a custom provider, changes nothing where none is known,
                and is refused where the credentials proved one. Left out, it stays as it is. At most 255
                characters.
            authentication_method: How the connection signs in: `federated`, where your account trusts
                Costnative and no secret is stored, or `providerDefault`, the provider's own way. A change
                needs the `credentials` of the new way in the same request. Left out, it stays as it is.
            credentials: What Costnative signs in to the provider with, in place of all it signs in with now.
                They take the names a create takes for the connection's `authentication_method`, and any other
                is refused with 400. They are saved once the provider accepts them, and no answer ever shows
                them. A custom provider takes none. Left out, they stay as they are.
            settings: What the connection reads and how, in place of all its settings, so send them whole.
                Null or an empty object removes them all. Left out, they stay as they are. An AWS connection
                that keeps its `export_bucket` also keeps an `export_prefix` and `export_name` you do not
                send, and one that names another bucket stores their defaults.
            custom_provider: What the uploads of a custom provider hold and how they are read, in place of all
                of it, so send it whole. Null returns it to FOCUS CSV files. Left out, it stays as it is.
                Every other provider takes only null.
            sync_interval_minutes: How often the connection is collected on its own, in minutes. Some
                providers allow no less than several hours. Left out, it stays as it is. From 60 to 10080.
            is_automatic_sync_enabled: Whether Costnative collects the connection on its own. Off, it is
                collected only on request. Left out, it stays as it is.
            collect_hourly: Whether to also keep the connection's cost by the UTC hour, for the past 62 days.
                Turned on, those days are filled from the data already collected. For AWS and Google Cloud
                only. Left out, it stays as it is.
            repeats_connected_bill: Whether totals and tracked spend leave the connection's cost out unless a
                read names it, because another connection already brings the same bill. For LiteLLM only. Left
                out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(connection_id,),
            json=UpdateConnectionRequest(
                name=name,
                description=description,
                account_id=account_id,
                authentication_method=authentication_method,
                credentials=credentials,
                settings=settings,
                custom_provider=custom_provider,
                sync_interval_minutes=sync_interval_minutes,
                is_automatic_sync_enabled=is_automatic_sync_enabled,
                collect_hourly=collect_hourly,
                repeats_connected_bill=repeats_connected_bill,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def upload_custom_costs(
        self,
        connection_id: str,
        *,
        files: Sequence[Upload],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CustomCostUpload:
        """Upload cost files.

        Uploads one run of a FOCUS cost export to a custom provider: every file of the run in a repeated
        multipart field `file`, each .csv or .csv.gz with the same header, up to 90 MB together. The upload is
        accepted as pending and processed in the background; if any row is invalid nothing is committed and
        the upload fails with its errors. A row that conflicts with another line, or whose day a later upload
        already replaced, is left out while the rest are saved, and the upload is then partiallyCompleted. A
        completed upload replaces the provider's cost for every day from its first charge to its last. Its
        rows count toward the organization's monthly volume, one row for each day a cost is spread over, and
        the upload is checked whole before any day is committed: one that would pass a monthly volume limit
        set for the organization, or is processed while cost collection is paused, fails and commits nothing.
        An organization has at most 5 uploads waiting or being processed at once, one deleted before it
        finished counting for 5 minutes after the delete; a further upload, or one sent once its custom
        connections have committed the day's cost records or bytes, is refused with 429 and nothing is stored.
        A provider created with `customProvider.uploadFormat` `eInvoice` takes one e-invoice per upload
        instead: an XRechnung, ZUGFeRD or Factur-X invoice of profile EN 16931 or above, as an .xml file or a
        PDF that embeds it, up to 20 MiB. It is read when it is received, and refused with its reason if it
        cannot be. Its lines become the cost; its VAT is shown in the upload's invoice and never counted. A
        provider collects one seller's invoices: the seller of its first. The identical invoice sent again
        answers 200 with its first upload, another document under the same number 409, and a corrected invoice
        (384) replaces the invoice it names, which must be an upload of the provider. One corrected invoice
        stands for an invoice: a second correction of it, or a document a correction replaced sent again, is
        refused with 422 naming the correction that stands, and a later change is a corrected invoice naming
        that one. An invoice that another connection of the organization already holds is refused with 422
        naming its upload. A Hetzner import, a provider created with `customProvider.uploadFormat`
        `hetznerStatement` and its `hetznerCustomerNumber`, takes one Hetzner usage statement per upload
        instead: the .csv file its detailed usage page downloads, up to 90 MB. It is read with the import's
        customer number when it is received, and refused naming the format if it is not a statement. Its lines
        are added as cost at their net amounts and change no other day. The same statement sent again answers
        200 with its first upload, and one sharing lines with another live statement upload of the import 409.
        A provider created with `customProvider.uploadFormat` `mappedCsv` takes cost CSVs in another layout,
        received as a FOCUS run is and read through the provider's `customProvider.columnMapping`, which names
        which column fills each cost field, the fixed values, the columns kept as tags, and the file's
        delimiter, decimal separator, date format and encoding (utf-8 or windows-1252). An upload to such a
        provider before it has a `columnMapping` is refused with 400 naming it. Each upload keeps the mapping
        it arrived with, so a later change to it applies from the next upload on. Needs an organization token
        with `manageConnections`.

        It sends `POST /v1/connections/{connectionId}/custom-cost-uploads`.

        Args:
            connection_id: The connection's ID.
            files: The files of one export run, each sent as a `file` part. Required. At most 50.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPLOAD_CUSTOM_COSTS,
            ids=(connection_id,),
            files=UploadCustomCostsRequest(file=upload_files(files)).to_multipart(),
            timeout=timeout,
            response_info=response_info,
        )
