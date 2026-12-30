"""Generated from the Public API document. Do not edit."""

from __future__ import annotations

import builtins
from collections.abc import Mapping, Sequence
from typing import Any

from .._core import AsyncResource, Operation, Resource, ResponseInfo
from .._values import as_list
from ..models.ai_usage_item_request import AiUsageItemRequest
from ..models.ai_usage_metrics import AiUsageMetrics
from ..models.ai_usage_metrics_export import AiUsageMetricsExport
from ..models.ai_usage_receipt import AiUsageReceipt
from ..models.send_ai_usage_request import SendAiUsageRequest
from ..types import UNSET, Unset

_SEND: Operation[AiUsageReceipt] = Operation(
    "ai_usage.send", "POST", "/v1/ai-usage", {200: AiUsageReceipt.from_dict}
)
_SEND_METRICS: Operation[AiUsageMetrics] = Operation(
    "ai_usage.send_metrics",
    "POST",
    "/v1/ai-usage/otlp/v1/metrics",
    {200: AiUsageMetrics.from_dict},
)


class AiUsageResource(Resource):
    """The operations of ``client.ai_usage``."""

    def send(
        self,
        *,
        items: Sequence[AiUsageItemRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AiUsageReceipt:
        """Send AI usage.

        Adds the tokens your own application used to the token's workspace, by day, feature, team, customer
        and environment. The cost is yours when you send one, and otherwise the tokens at the maker's list
        price. A model without a known price has no cost. Both are estimates and never part of a bill, report
        or budget. A request sent twice counts once, so give each call its own time. A label longer than 256
        characters or holding an @ is stored empty. It takes a workspace token: an organization token is
        refused with 403. Needs a token with `sendAiUsage` on the workspace.

        It sends `POST /v1/ai-usage`.

        Args:
            items: The usage to add. Required. One refused item refuses them all. At least 1 and at most 500.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SEND,
            json=SendAiUsageRequest(items=as_list(items)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    def send_metrics(
        self,
        *,
        resource_metrics: builtins.list[dict[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AiUsageMetrics:
        """Send AI usage metrics.

        Accepts an OpenTelemetry metrics export (OTLP over HTTP, protobuf or JSON, optionally gzip-compressed)
        from Claude Code or Codex and adds its tokens and estimated cost to the token's workspace, by day.
        Point the tool's metrics exporter at this URL. It counts `claude_code.token.usage`,
        `claude_code.cost.usage` and `codex.turn.token_usage`, and ignores every other metric. Codex sends no
        cost, so its tokens are estimated at the model's list price, and have no estimate where a price is
        missing. It keeps only the model and the team, and from Claude Code alone also the query source,
        agent, skill, repository name and reasoning effort. A request sent twice counts once. Data points it
        refuses, such as cumulative ones or ones older than seven days, are named in `partial_success`.
        Codex's `total` and `reasoning_output` repeat its other token types and are skipped without being
        named. The answer comes in the format of the request, protobuf or JSON. It takes a workspace token: an
        organization token is refused with 403. Needs a token with `sendAiUsage` on the workspace.

        It sends `POST /v1/ai-usage/otlp/v1/metrics`.

        Args:
            resource_metrics: The exported metrics by the resource they describe, as OTLP's JSON encoding
                writes them.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return self._client._send(
            _SEND_METRICS,
            json=AiUsageMetricsExport(resource_metrics=resource_metrics).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )


class AsyncAiUsageResource(AsyncResource):
    """The operations of ``client.ai_usage``."""

    async def send(
        self,
        *,
        items: Sequence[AiUsageItemRequest | Mapping[str, Any]],
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AiUsageReceipt:
        """Send AI usage.

        Adds the tokens your own application used to the token's workspace, by day, feature, team, customer
        and environment. The cost is yours when you send one, and otherwise the tokens at the maker's list
        price. A model without a known price has no cost. Both are estimates and never part of a bill, report
        or budget. A request sent twice counts once, so give each call its own time. A label longer than 256
        characters or holding an @ is stored empty. It takes a workspace token: an organization token is
        refused with 403. Needs a token with `sendAiUsage` on the workspace.

        It sends `POST /v1/ai-usage`.

        Args:
            items: The usage to add. Required. One refused item refuses them all. At least 1 and at most 500.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SEND,
            json=SendAiUsageRequest(items=as_list(items)).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )

    async def send_metrics(
        self,
        *,
        resource_metrics: builtins.list[dict[str, Any]] | None | Unset = UNSET,
        timeout: float | None = None,
        response_info: ResponseInfo | None = None,
    ) -> AiUsageMetrics:
        """Send AI usage metrics.

        Accepts an OpenTelemetry metrics export (OTLP over HTTP, protobuf or JSON, optionally gzip-compressed)
        from Claude Code or Codex and adds its tokens and estimated cost to the token's workspace, by day.
        Point the tool's metrics exporter at this URL. It counts `claude_code.token.usage`,
        `claude_code.cost.usage` and `codex.turn.token_usage`, and ignores every other metric. Codex sends no
        cost, so its tokens are estimated at the model's list price, and have no estimate where a price is
        missing. It keeps only the model and the team, and from Claude Code alone also the query source,
        agent, skill, repository name and reasoning effort. A request sent twice counts once. Data points it
        refuses, such as cumulative ones or ones older than seven days, are named in `partial_success`.
        Codex's `total` and `reasoning_output` repeat its other token types and are skipped without being
        named. The answer comes in the format of the request, protobuf or JSON. It takes a workspace token: an
        organization token is refused with 403. Needs a token with `sendAiUsage` on the workspace.

        It sends `POST /v1/ai-usage/otlp/v1/metrics`.

        Args:
            resource_metrics: The exported metrics by the resource they describe, as OTLP's JSON encoding
                writes them.
            timeout: The seconds each attempt may take, in place of the client's `timeout`. 0 sets no limit.
            response_info: Filled with what the answer says beside its body.
        """
        return await self._client._send(
            _SEND_METRICS,
            json=AiUsageMetricsExport(resource_metrics=resource_metrics).to_dict(),
            timeout=timeout,
            response_info=response_info,
        )
