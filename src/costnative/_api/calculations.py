"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import as_list
from ..models.calculation import Calculation
from ..models.calculation_display import CalculationDisplay
from ..models.calculation_input_request import CalculationInputRequest
from ..models.calculation_page import CalculationPage
from ..models.create_calculation_request import CreateCalculationRequest
from ..models.update_calculation_request import UpdateCalculationRequest
from ..types import UNSET, Unset

_CREATE: Operation[Calculation] = Operation(
    "calculations.create",
    "POST",
    "/v1/calculations",
    {201: Calculation.from_dict},
    idempotent=True,
    versioned=True,
)
_DELETE: Operation[None] = Operation(
    "calculations.delete", "DELETE", "/v1/calculations/{calculationId}", {}
)
_GET: Operation[Calculation] = Operation(
    "calculations.get",
    "GET",
    "/v1/calculations/{calculationId}",
    {200: Calculation.from_dict},
    versioned=True,
)
_LIST: Operation[CalculationPage] = Operation(
    "calculations.list",
    "GET",
    "/v1/calculations",
    {200: CalculationPage.from_dict},
    largest_page=100,
)
_UPDATE: Operation[Calculation] = Operation(
    "calculations.update",
    "PATCH",
    "/v1/calculations/{calculationId}",
    {200: Calculation.from_dict},
    versioned=True,
)


class CalculationsResource(Resource):
    """The operations of ``client.calculations``."""

    def create(
        self,
        *,
        name: str,
        inputs: Sequence[CalculationInputRequest | Mapping[str, Any]],
        formula: str,
        workspace_id: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        display: CalculationDisplay | str | Unset = UNSET,
        scale: int | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Create calculation.

        Creates a calculation, a figure such as a cache hit rate that any cost report of the workspace reads
        over its own rows. A workspace holds a bounded number of calculations: past it, the request is refused
        with 422 limit_exceeded. Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/calculations`.

        Args:
            name: The calculation's name, unique in the workspace whatever its casing. Spaces around it are
                removed. At most 200 characters.
            inputs: The inputs of the formula, one for each letter it names. They are answered in the order of
                their letters. At most 4.
            formula: The formula, such as `A / (A + B)`. It has to name every input and no other. At most 200
                characters.
            workspace_id: The workspace to create the calculation in. Left out, it is the client's
                `workspace_id`.
            description: What the calculation is for, in the words of whoever keeps it. Spaces around it are
                removed. Left out or blank, it has none. At most 500 characters.
            display: How the figure is shown: as a `number` or as a `percent`, whose formula gives a part of 1
                and whose figure is 75 for a result of 0.75. Left out, it is `number`.
            scale: How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
                only 1. Left out, it is `1`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _CREATE,
            json=CreateCalculationRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                inputs=as_list(inputs),
                formula=formula,
                description=description,
                display=display,
                scale=scale,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    def delete(
        self,
        calculation_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete calculation.

        Deletes a calculation. Refused with 409 in_use, naming them, while cost reports or dashboards read it.
        Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _DELETE,
            ids=(calculation_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    def get(
        self,
        calculation_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Get calculation.

        Returns a calculation's definition. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET, ids=(calculation_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Calculation, CalculationPage]:
        """List calculations.

        Returns a workspace's calculations by name. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/calculations`.

        Args:
            workspace_id: The workspace whose calculations are listed. Left out, it is the client's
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
        calculation_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        inputs: Sequence[CalculationInputRequest | Mapping[str, Any]] | Unset = UNSET,
        formula: str | Unset = UNSET,
        display: CalculationDisplay | str | Unset = UNSET,
        scale: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Update calculation.

        Changes the fields the body names. A field left out keeps its value and a null description clears it.
        The inputs are replaced whole, and the result is checked as one definition. A share link shows its
        report's calculations as they are saved, so changing the figure of one a live link shows reads cost.
        Needs a token with `manageBusinessMetrics` on the workspace. It also needs `viewCosts` to change what
        a live share link shows.

        It sends `PATCH /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            name: The calculation's name, unique in the workspace whatever its casing. Spaces around it are
                removed. Left out, it stays as it is. At most 200 characters.
            description: What the calculation is for, in the words of whoever keeps it. Spaces around it are
                removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
            inputs: The inputs of the formula, in place of the current ones. The formula has to name every
                input and no other. They are answered in the order of their letters. Left out, they stay as
                they are. At most 4.
            formula: The formula, such as `A / (A + B)`. It has to name every input and no other. Left out, it
                stays as it is. At most 200 characters.
            display: How the figure is shown: as a `number` or as a `percent`, whose formula gives a part of 1
                and whose figure is 75 for a result of 0.75. Left out, it stays as it is.
            scale: How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
                only 1. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _UPDATE,
            ids=(calculation_id,),
            json=UpdateCalculationRequest(
                name=name,
                description=description,
                inputs=as_list(inputs),
                formula=formula,
                display=display,
                scale=scale,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCalculationsResource(AsyncResource):
    """The operations of ``client.calculations``."""

    async def create(
        self,
        *,
        name: str,
        inputs: Sequence[CalculationInputRequest | Mapping[str, Any]],
        formula: str,
        workspace_id: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        display: CalculationDisplay | str | Unset = UNSET,
        scale: int | Unset = UNSET,
        idempotency_key: str | None = None,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Create calculation.

        Creates a calculation, a figure such as a cache hit rate that any cost report of the workspace reads
        over its own rows. A workspace holds a bounded number of calculations: past it, the request is refused
        with 422 limit_exceeded. Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `POST /v1/calculations`.

        Args:
            name: The calculation's name, unique in the workspace whatever its casing. Spaces around it are
                removed. At most 200 characters.
            inputs: The inputs of the formula, one for each letter it names. They are answered in the order of
                their letters. At most 4.
            formula: The formula, such as `A / (A + B)`. It has to name every input and no other. At most 200
                characters.
            workspace_id: The workspace to create the calculation in. Left out, it is the client's
                `workspace_id`.
            description: What the calculation is for, in the words of whoever keeps it. Spaces around it are
                removed. Left out or blank, it has none. At most 500 characters.
            display: How the figure is shown: as a `number` or as a `percent`, whose formula gives a part of 1
                and whose figure is 75 for a result of 0.75. Left out, it is `number`.
            scale: How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
                only 1. Left out, it is `1`.
            idempotency_key: Names this call, so that running it again answers what the first run created.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _CREATE,
            json=CreateCalculationRequest(
                workspace_id=self._client._needed_workspace(workspace_id),
                name=name,
                inputs=as_list(inputs),
                formula=formula,
                description=description,
                display=display,
                scale=scale,
            ).to_dict(),
            idempotency_key=idempotency_key,
            timeout=timeout,
            response_info=response_info,
        )

    async def delete(
        self,
        calculation_id: str,
        *,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> None:
        """Delete calculation.

        Deletes a calculation. Refused with 409 in_use, naming them, while cost reports or dashboards read it.
        Needs a token with `manageBusinessMetrics` on the workspace.

        It sends `DELETE /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _DELETE,
            ids=(calculation_id,),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )

    async def get(
        self,
        calculation_id: str,
        *,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Get calculation.

        Returns a calculation's definition. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET, ids=(calculation_id,), timeout=timeout, response_info=response_info
        )

    def list(
        self,
        *,
        workspace_id: str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Calculation, CalculationPage]:
        """List calculations.

        Returns a workspace's calculations by name. Needs a token with `viewCostReports` on the workspace.

        It sends `GET /v1/calculations`.

        Args:
            workspace_id: The workspace whose calculations are listed. Left out, it is the client's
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
        calculation_id: str,
        *,
        name: str | Unset = UNSET,
        description: None | str | Unset = UNSET,
        inputs: Sequence[CalculationInputRequest | Mapping[str, Any]] | Unset = UNSET,
        formula: str | Unset = UNSET,
        display: CalculationDisplay | str | Unset = UNSET,
        scale: int | Unset = UNSET,
        if_match: str | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> Calculation:
        """Update calculation.

        Changes the fields the body names. A field left out keeps its value and a null description clears it.
        The inputs are replaced whole, and the result is checked as one definition. A share link shows its
        report's calculations as they are saved, so changing the figure of one a live link shows reads cost.
        Needs a token with `manageBusinessMetrics` on the workspace. It also needs `viewCosts` to change what
        a live share link shows.

        It sends `PATCH /v1/calculations/{calculationId}`.

        Args:
            calculation_id: The calculation's ID.
            name: The calculation's name, unique in the workspace whatever its casing. Spaces around it are
                removed. Left out, it stays as it is. At most 200 characters.
            description: What the calculation is for, in the words of whoever keeps it. Spaces around it are
                removed. Null or a blank one removes it. Left out, it stays as it is. At most 500 characters.
            inputs: The inputs of the formula, in place of the current ones. The formula has to name every
                input and no other. They are answered in the order of their letters. Left out, they stay as
                they are. At most 4.
            formula: The formula, such as `A / (A + B)`. It has to name every input and no other. Left out, it
                stays as it is. At most 200 characters.
            display: How the figure is shown: as a `number` or as a `percent`, whose formula gives a part of 1
                and whose figure is 75 for a result of 0.75. Left out, it stays as it is.
            scale: How many units the figure is for: 1, 100, 1000, 1000000 or 1000000000. A `percent` takes
                only 1. Left out, it stays as it is.
            if_match: The `etag` of the object. The call then applies only while it is unchanged.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _UPDATE,
            ids=(calculation_id,),
            json=UpdateCalculationRequest(
                name=name,
                description=description,
                inputs=as_list(inputs),
                formula=formula,
                display=display,
                scale=scale,
            ).to_dict(),
            if_match=if_match,
            timeout=timeout,
            response_info=response_info,
        )
