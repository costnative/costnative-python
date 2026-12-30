"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource
from ..models.currency import Currency
from ..models.currency_page import CurrencyPage
from ..types import UNSET, Unset

_LIST: Operation[CurrencyPage] = Operation(
    "currencies.list",
    "GET",
    "/v1/currencies",
    {200: CurrencyPage.from_dict},
    largest_page=100,
)


class CurrenciesResource(Resource):
    """The operations of ``client.currencies``."""

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[Currency, CurrencyPage]:
        """List currencies.

        Returns the currencies exchange rates are published for, by code. Needs any valid token.

        It sends `GET /v1/currencies`.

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


class AsyncCurrenciesResource(AsyncResource):
    """The operations of ``client.currencies``."""

    def list(
        self,
        *,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[Currency, CurrencyPage]:
        """List currencies.

        Returns the currencies exchange rates are published for, by code. Needs any valid token.

        It sends `GET /v1/currencies`.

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
