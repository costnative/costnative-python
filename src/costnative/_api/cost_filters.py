"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from ..models.cost_filter_translation import CostFilterTranslation
from ..models.translate_cost_filter_request import TranslateCostFilterRequest
from ..types import UNSET, Unset

_TRANSLATE: Operation[CostFilterTranslation] = Operation(
    "cost_filters.translate",
    "POST",
    "/v1/cost-filters/translate",
    {200: CostFilterTranslation.from_dict},
)


class CostFiltersResource(Resource):
    """The operations of ``client.cost_filters``."""

    def translate(
        self,
        *,
        filter_: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostFilterTranslation:
        """Translate a cost filter.

        Reads a cost filter written as its JSON document or as CQL text, such as costs.provider = 'aws' AND
        costs.region LIKE 'eu-%', and returns both canonical spellings without saving anything. A filter that
        does not parse returns 400 with the position of the error. Every filter parameter and field of this
        API accepts either spelling; CQL is described in the documentation's guide Filter with CQL. Needs a
        token with `viewCosts`.

        It sends `POST /v1/cost-filters/translate`.

        Args:
            filter_: The filter as its JSON document or as CQL text. Omitted means no filter.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _TRANSLATE,
            json=TranslateCostFilterRequest(filter_=filter_).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncCostFiltersResource(AsyncResource):
    """The operations of ``client.cost_filters``."""

    async def translate(
        self,
        *,
        filter_: None | str | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> CostFilterTranslation:
        """Translate a cost filter.

        Reads a cost filter written as its JSON document or as CQL text, such as costs.provider = 'aws' AND
        costs.region LIKE 'eu-%', and returns both canonical spellings without saving anything. A filter that
        does not parse returns 400 with the position of the error. Every filter parameter and field of this
        API accepts either spelling; CQL is described in the documentation's guide Filter with CQL. Needs a
        token with `viewCosts`.

        It sends `POST /v1/cost-filters/translate`.

        Args:
            filter_: The filter as its JSON document or as CQL text. Omitted means no filter.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _TRANSLATE,
            json=TranslateCostFilterRequest(filter_=filter_).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
