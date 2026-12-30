"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.create_lookup_table_request import CreateLookupTableRequest
from ..models.lookup_table import LookupTable
from ..models.lookup_table_column_request import LookupTableColumnRequest
from ..models.lookup_table_entry_request import LookupTableEntryRequest
from ..models.lookup_table_key_field import LookupTableKeyField
from ..models.lookup_table_page import LookupTablePage
from ..models.lookup_table_pattern_request import LookupTablePatternRequest
from ..models.update_lookup_table_request import UpdateLookupTableRequest
from ..types import UNSET, Unset

_CREATE: Operation[LookupTable] = Operation(
    "lookup_tables.create",
    "POST",
    "/v1/lookup-tables",
    {201: LookupTable.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "lookup_tables.delete", "DELETE", "/v1/lookup-tables/{lookupTableId}", {}
)
_GET: Operation[LookupTable] = Operation(
    "lookup_tables.get",
    "GET",
    "/v1/lookup-tables/{lookupTableId}",
    {200: LookupTable.from_dict},
    versioned=True,
)
_LIST: Operation[LookupTablePage] = Operation(
    "lookup_tables.list",
    "GET",
    "/v1/lookup-tables",
    {200: LookupTablePage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[LookupTable] = Operation(
    "lookup_tables.update",
    "PATCH",
    "/v1/lookup-tables/{lookupTableId}",
    {200: LookupTable.from_dict},
    versioned=True,
)


class LookupTablesResource(Resource):
    """The operations of ``client.lookup_tables``."""

    def create(
        self,
        *,
        name: str,
        key_field: LookupTableKeyField | str,
        columns: Sequence[LookupTableColumnRequest | Mapping[str, Any]],
        workspace_id: str | Unset = UNSET,
        key_tag_key: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        entries: Sequence[LookupTableEntryRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        patterns: Sequence[LookupTablePatternRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Create a lookup table.

        Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/lookup-tables`.

        Args:
            name: The lookup table's name. Spaces around it are removed. At most 100 characters.
            key_field: The field of a cost line the table looks up: `subAccount`, `billingAccount`,
                `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
            columns: The table's columns, each with a name of its own, which cost reports, filters and
                allocation rules can read. From 1 to 5.
            workspace_id: The workspace to create the lookup table in. Left out, it is the client's
                `workspace_id`.
            key_tag_key: The tag key the table looks up. Required when `key_field` is `tag`, refused
                otherwise. At most 142 characters.
            filter_: Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the cost
                filter document. It can read the provider and the fields `key_field` takes. Left out, the
                table applies to all cost. At most 5 conditions.
            entries: The values for each key. Left out, the table has no entries. At most 10,000.
            patterns: The values for keys no entry in force names, in the order they are tried. Left out, the
                table has no patterns. At most 100.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateLookupTableRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                key_field=key_field,
                columns=as_list(columns),
                key_tag_key=key_tag_key,
                filter_=filter_,
                entries=as_list(entries),
                patterns=as_list(patterns),
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        lookup_table_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete a lookup table.

        Removes the table with its entries and patterns. Refused with 409 in_use while an allocation rule,
        cost report, dashboard, budget, cost alert, report schedule or saved filter reads one of its columns.
        Needs a token with `manageCostAllocation` on the workspace.

        It sends `DELETE /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(lookup_table_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        lookup_table_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Get a lookup table with its entries and patterns.

        Needs a token with `viewCostAllocation` on the workspace.

        It sends `GET /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(lookup_table_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[LookupTable, LookupTablePage]:
        """List lookup tables.

        Returns the workspace's lookup tables by name, paged, each without its entries. Needs a token with
        `viewCostAllocation` on the workspace.

        It sends `GET /v1/lookup-tables`.

        Args:
            workspace_id: The workspace whose lookup tables are listed. Left out, it is the client's
                `workspace_id`.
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
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    def update(
        self,
        lookup_table_id: str,
        *,
        name: str | Unset = UNSET,
        key_field: LookupTableKeyField | str | Unset = UNSET,
        key_tag_key: None | str | Unset = UNSET,
        columns: Sequence[LookupTableColumnRequest | Mapping[str, Any]] | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        entries: Sequence[LookupTableEntryRequest | Mapping[str, Any]] | Unset = UNSET,
        patterns: Sequence[LookupTablePatternRequest | Mapping[str, Any]]
        | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Update lookup table.

        Changes the fields the body names, and a field left out keeps its value. Columns, entries and patterns
        are each replaced whole. Columns in another order keep each entry's values, and a change that adds,
        renames or removes a column needs the entries and patterns the table has, with a value for every
        column. A null filter applies the table to every row, and an empty list of entries or patterns removes
        them all. Lookups are read at query time, so a change restates every past month that reads the table.
        Refused with 409 in_use when it removes or renames a column an allocation rule, cost report,
        dashboard, budget, cost alert, report schedule or saved filter reads. Needs a token with
        `manageCostAllocation` on the workspace.

        It sends `PATCH /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            name: The lookup table's name. Spaces around it are removed. Left out, it stays as it is. At most
                100 characters.
            key_field: The field of a cost line the table looks up: `subAccount`, `billingAccount`,
                `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
                `tag` needs a `key_tag_key`, and any other field drops the one the table has. Left out, it
                stays as it is.
            key_tag_key: The tag key the table looks up. A table with the `key_field` `tag` always names one,
                so `null` is refused there. A tag key is refused for any other field. Left out, it stays as it
                is. At most 142 characters.
            columns: Replaces the table's columns. In another order, entries and patterns keep each value with
                its column. When a column is added, renamed or removed, send the `entries` and `patterns` the
                table has too, or an empty list to remove them. Left out, the columns stay as they are. From 1
                to 5.
            filter_: Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the cost
                filter document. It can read the provider and the fields `key_field` takes. Null applies the
                table to all cost. Left out, it stays as it is. At most 5 conditions.
            entries: Replaces the table's entries. An empty list removes them all, and null is refused. Left
                out, they stay as they are. At most 10,000.
            patterns: Replaces the table's patterns, in the order they are tried. An empty list removes them
                all, and null is refused. Left out, they stay as they are. At most 100.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(lookup_table_id,),
            json=UpdateLookupTableRequest(
                name=name,
                key_field=key_field,
                key_tag_key=key_tag_key,
                columns=as_list(columns),
                filter_=filter_,
                entries=as_list(entries),
                patterns=as_list(patterns),
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncLookupTablesResource(AsyncResource):
    """The operations of ``client.lookup_tables``."""

    async def create(
        self,
        *,
        name: str,
        key_field: LookupTableKeyField | str,
        columns: Sequence[LookupTableColumnRequest | Mapping[str, Any]],
        workspace_id: str | Unset = UNSET,
        key_tag_key: None | str | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        entries: Sequence[LookupTableEntryRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        patterns: Sequence[LookupTablePatternRequest | Mapping[str, Any]]
        | None
        | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Create a lookup table.

        Needs a token with `manageCostAllocation` on the workspace.

        It sends `POST /v1/lookup-tables`.

        Args:
            name: The lookup table's name. Spaces around it are removed. At most 100 characters.
            key_field: The field of a cost line the table looks up: `subAccount`, `billingAccount`,
                `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
            columns: The table's columns, each with a name of its own, which cost reports, filters and
                allocation rules can read. From 1 to 5.
            workspace_id: The workspace to create the lookup table in. Left out, it is the client's
                `workspace_id`.
            key_tag_key: The tag key the table looks up. Required when `key_field` is `tag`, refused
                otherwise. At most 142 characters.
            filter_: Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the cost
                filter document. It can read the provider and the fields `key_field` takes. Left out, the
                table applies to all cost. At most 5 conditions.
            entries: The values for each key. Left out, the table has no entries. At most 10,000.
            patterns: The values for keys no entry in force names, in the order they are tried. Left out, the
                table has no patterns. At most 100.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateLookupTableRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                key_field=key_field,
                columns=as_list(columns),
                key_tag_key=key_tag_key,
                filter_=filter_,
                entries=as_list(entries),
                patterns=as_list(patterns),
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        lookup_table_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete a lookup table.

        Removes the table with its entries and patterns. Refused with 409 in_use while an allocation rule,
        cost report, dashboard, budget, cost alert, report schedule or saved filter reads one of its columns.
        Needs a token with `manageCostAllocation` on the workspace.

        It sends `DELETE /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(lookup_table_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        lookup_table_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Get a lookup table with its entries and patterns.

        Needs a token with `viewCostAllocation` on the workspace.

        It sends `GET /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(lookup_table_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[LookupTable, LookupTablePage]:
        """List lookup tables.

        Returns the workspace's lookup tables by name, paged, each without its entries. Needs a token with
        `viewCostAllocation` on the workspace.

        It sends `GET /v1/lookup-tables`.

        Args:
            workspace_id: The workspace whose lookup tables are listed. Left out, it is the client's
                `workspace_id`.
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
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )

    async def update(
        self,
        lookup_table_id: str,
        *,
        name: str | Unset = UNSET,
        key_field: LookupTableKeyField | str | Unset = UNSET,
        key_tag_key: None | str | Unset = UNSET,
        columns: Sequence[LookupTableColumnRequest | Mapping[str, Any]] | Unset = UNSET,
        filter_: None | str | Unset = UNSET,
        entries: Sequence[LookupTableEntryRequest | Mapping[str, Any]] | Unset = UNSET,
        patterns: Sequence[LookupTablePatternRequest | Mapping[str, Any]]
        | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> LookupTable:
        """Update lookup table.

        Changes the fields the body names, and a field left out keeps its value. Columns, entries and patterns
        are each replaced whole. Columns in another order keep each entry's values, and a change that adds,
        renames or removes a column needs the entries and patterns the table has, with a value for every
        column. A null filter applies the table to every row, and an empty list of entries or patterns removes
        them all. Lookups are read at query time, so a change restates every past month that reads the table.
        Refused with 409 in_use when it removes or renames a column an allocation rule, cost report,
        dashboard, budget, cost alert, report schedule or saved filter reads. Needs a token with
        `manageCostAllocation` on the workspace.

        It sends `PATCH /v1/lookup-tables/{lookupTableId}`.

        Args:
            lookup_table_id: The lookup table's ID.
            name: The lookup table's name. Spaces around it are removed. Left out, it stays as it is. At most
                100 characters.
            key_field: The field of a cost line the table looks up: `subAccount`, `billingAccount`,
                `serviceName`, `serviceCategory`, `region`, `resourceGroup`, `cluster`, `namespace` or `tag`.
                `tag` needs a `key_tag_key`, and any other field drops the one the table has. Left out, it
                stays as it is.
            key_tag_key: The tag key the table looks up. A table with the `key_field` `tag` always names one,
                so `null` is refused there. A tag key is refused for any other field. Left out, it stays as it
                is. At most 142 characters.
            columns: Replaces the table's columns. In another order, entries and patterns keep each value with
                its column. When a column is added, renamed or removed, send the `entries` and `patterns` the
                table has too, or an empty list to remove them. Left out, the columns stay as they are. From 1
                to 5.
            filter_: Which cost the table applies to, as CQL such as `costs.provider = 'gcp'` or as the cost
                filter document. It can read the provider and the fields `key_field` takes. Null applies the
                table to all cost. Left out, it stays as it is. At most 5 conditions.
            entries: Replaces the table's entries. An empty list removes them all, and null is refused. Left
                out, they stay as they are. At most 10,000.
            patterns: Replaces the table's patterns, in the order they are tried. An empty list removes them
                all, and null is refused. Left out, they stay as they are. At most 100.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(lookup_table_id,),
            json=UpdateLookupTableRequest(
                name=name,
                key_field=key_field,
                key_tag_key=key_tag_key,
                columns=as_list(columns),
                filter_=filter_,
                entries=as_list(entries),
                patterns=as_list(patterns),
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
