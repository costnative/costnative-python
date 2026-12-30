"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import datetime

from .._core import AsyncPages, AsyncResource, Operation, Pages, Resource, ResponseInfo
from .._values import sent_day
from ..models.exchange_rate import ExchangeRate
from ..models.exchange_rate_page import ExchangeRatePage
from ..types import UNSET, Unset

_GET: Operation[ExchangeRate] = Operation(
    "exchange_rates.get",
    "GET",
    "/v1/exchange-rates/rate",
    {200: ExchangeRate.from_dict},
)
_LIST: Operation[ExchangeRatePage] = Operation(
    "exchange_rates.list",
    "GET",
    "/v1/exchange-rates",
    {200: ExchangeRatePage.from_dict},
    largest_page=100,
)


class ExchangeRatesResource(Resource):
    """The operations of ``client.exchange_rates``."""

    def get(
        self,
        *,
        base_currency: str,
        target_currency: str,
        date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ExchangeRate:
        """Get exchange rate.

        Returns the rate for a currency pair from the last ECB publication on or before date, named in
        effectiveDate; the latest publication when date is omitted or later. Every pair derives through the
        euro, so inverse and cross pairs are computed from the euro rates. A pair with no rate published on
        that day answers 404. Needs any valid token.

        It sends `GET /v1/exchange-rates/rate`.

        Args:
            base_currency: The currency to convert from, as an ISO 4217 code such as `USD`.
            target_currency: The currency to convert to, as an ISO 4217 code such as `EUR`.
            date: The day to price. Takes the last publication on or before it, named in `effective_date`;
                defaults to the latest publication day. Not before 1999-01-04.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _GET,
            query={
                "baseCurrency": base_currency,
                "targetCurrency": target_currency,
                "date": sent_day("date", date),
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        target_currency: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> Pages[ExchangeRate, ExchangeRatePage]:
        """List exchange rates.

        Returns the published exchange rates over a window of publication days, paged; the window defaults to
        the latest publication day. The earliest day comes first, and the rates of a day are by
        targetCurrency. Every listed rate is from the euro. For any other pair read GET
        /v1/exchange-rates/rate. Needs any valid token.

        It sends `GET /v1/exchange-rates`.

        Args:
            start_date: The first publication day listed, included. Defaults to the latest publication day, or
                to endDate when that is earlier.
            end_date: The last publication day listed, included. Defaults to the latest publication day.
            target_currency: Only the rates to this currency, as an ISO 4217 code such as `USD`.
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
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "targetCurrency": target_currency,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )


class AsyncExchangeRatesResource(AsyncResource):
    """The operations of ``client.exchange_rates``."""

    async def get(
        self,
        *,
        base_currency: str,
        target_currency: str,
        date: datetime.date | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> ExchangeRate:
        """Get exchange rate.

        Returns the rate for a currency pair from the last ECB publication on or before date, named in
        effectiveDate; the latest publication when date is omitted or later. Every pair derives through the
        euro, so inverse and cross pairs are computed from the euro rates. A pair with no rate published on
        that day answers 404. Needs any valid token.

        It sends `GET /v1/exchange-rates/rate`.

        Args:
            base_currency: The currency to convert from, as an ISO 4217 code such as `USD`.
            target_currency: The currency to convert to, as an ISO 4217 code such as `EUR`.
            date: The day to price. Takes the last publication on or before it, named in `effective_date`;
                defaults to the latest publication day. Not before 1999-01-04.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _GET,
            query={
                "baseCurrency": base_currency,
                "targetCurrency": target_currency,
                "date": sent_day("date", date),
            },
            timeout=timeout,
            response_info=response_info,
        )

    def list(
        self,
        *,
        start_date: datetime.date | None | Unset = UNSET,
        end_date: datetime.date | None | Unset = UNSET,
        target_currency: None | str | Unset = UNSET,
        page: int | Unset = UNSET,
        limit: int | Unset = UNSET,
        timeout: float | None = None,
    ) -> AsyncPages[ExchangeRate, ExchangeRatePage]:
        """List exchange rates.

        Returns the published exchange rates over a window of publication days, paged; the window defaults to
        the latest publication day. The earliest day comes first, and the rates of a day are by
        targetCurrency. Every listed rate is from the euro. For any other pair read GET
        /v1/exchange-rates/rate. Needs any valid token.

        It sends `GET /v1/exchange-rates`.

        Args:
            start_date: The first publication day listed, included. Defaults to the latest publication day, or
                to endDate when that is earlier.
            end_date: The last publication day listed, included. Defaults to the latest publication day.
            target_currency: Only the rates to this currency, as an ISO 4217 code such as `USD`.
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
                    "startDate": sent_day("start_date", start_date),
                    "endDate": sent_day("end_date", end_date),
                    "targetCurrency": target_currency,
                    "page": page,
                    "limit": limit,
                },
                (),
                timeout,
            ),
        )
