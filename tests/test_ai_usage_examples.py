"""The two functions the docs show for sending one call's usage, from a provider's recorded answer to the
item the API receives.

The usage fields are the providers' own: OpenAI's input figure includes the tokens read from and written to the
cache, Anthropic's leaves both out, and either of Anthropic's two can be null.
"""

import json
import unittest
from datetime import UTC, datetime
from types import SimpleNamespace
from typing import Any

from costnative import Costnative, models

from .fake_api import FakeApi, json_response


def send_openai_usage(client: Costnative, response, customer_id):
    usage = response.usage
    read = usage.input_tokens_details.cached_tokens
    # An older model's answer can leave the field out.
    written = getattr(usage.input_tokens_details, "cache_write_tokens", None) or 0
    item = models.AiUsageItemRequest(
        used_at=datetime.now(UTC),
        model_provider="openai",
        model=response.model,
        # OpenAI's input figure includes the tokens read from and written to the cache.
        input_tokens=usage.input_tokens - read - written,
        output_tokens=usage.output_tokens,
        cache_read_tokens=read,
        cache_write_tokens=written,
        customer_id=customer_id,
    )
    client.ai_usage.send(items=[item])


def send_anthropic_usage(client: Costnative, message, customer_id):
    usage = message.usage
    item = models.AiUsageItemRequest(
        used_at=datetime.now(UTC),
        model_provider="anthropic",
        model=message.model,
        input_tokens=usage.input_tokens,
        output_tokens=usage.output_tokens,
        cache_read_tokens=usage.cache_read_input_tokens or 0,
        cache_write_tokens=usage.cache_creation_input_tokens or 0,
        customer_id=customer_id,
    )
    client.ai_usage.send(items=[item])


OPENAI_ANSWER = """{
  "id": "resp_1", "object": "response", "created_at": 1797984000, "model": "gpt-5.6-sol",
  "usage": {
    "input_tokens": 12000,
    "input_tokens_details": {"cached_tokens": 4000, "cache_write_tokens": 7000},
    "output_tokens": 350,
    "output_tokens_details": {"reasoning_tokens": 120},
    "total_tokens": 12350
  }
}"""

ANTHROPIC_ANSWER = """{
  "id": "msg_1", "type": "message", "model": "claude-sonnet-4-5-20250929",
  "usage": {
    "input_tokens": 1000,
    "cache_creation_input_tokens": 7000,
    "cache_read_input_tokens": 4000,
    "output_tokens": 350
  }
}"""


def recorded(answer: str) -> Any:
    """The answer as a provider's client hands it over, with attributes for its fields."""
    return json.loads(answer, object_hook=lambda fields: SimpleNamespace(**fields))


class AiUsageExampleTests(unittest.TestCase):
    def sent(self, send: Any, answer: Any) -> dict[str, Any]:
        """The one item the API received, whose instant is checked here because each call takes its own."""
        api = FakeApi(
            json_response(
                200,
                {"countedItemCount": 1, "tooOldItemCount": 0, "tooFarAheadItemCount": 0, "pastDayLimitItemCount": 0},
            )
        )
        before = datetime.now(UTC)
        send(api.client(), answer, "acc_42")

        self.assertEqual(api.requests[0].url.path, "/v1/ai-usage")
        (item,) = json.loads(api.requests[0].content)["items"]
        self.assertTrue(before <= datetime.fromisoformat(item.pop("usedAt")) <= datetime.now(UTC))
        return item

    def test_openai_counts_the_cache_in_its_input_and_the_item_does_not(self) -> None:
        self.assertEqual(
            self.sent(send_openai_usage, recorded(OPENAI_ANSWER)),
            {
                "modelProvider": "openai",
                "model": "gpt-5.6-sol",
                "inputTokens": 1000,
                "outputTokens": 350,
                "cacheReadTokens": 4000,
                "cacheWriteTokens": 7000,
                "customerId": "acc_42",
            },
        )

    def test_an_openai_answer_without_cache_writes_sends_none(self) -> None:
        response = recorded(OPENAI_ANSWER)
        del response.usage.input_tokens_details.cache_write_tokens

        item = self.sent(send_openai_usage, response)

        self.assertEqual((item["inputTokens"], item["cacheReadTokens"], item["cacheWriteTokens"]), (8000, 4000, 0))

    def test_anthropic_states_the_cache_beside_its_input(self) -> None:
        self.assertEqual(
            self.sent(send_anthropic_usage, recorded(ANTHROPIC_ANSWER)),
            {
                "modelProvider": "anthropic",
                "model": "claude-sonnet-4-5-20250929",
                "inputTokens": 1000,
                "outputTokens": 350,
                "cacheReadTokens": 4000,
                "cacheWriteTokens": 7000,
                "customerId": "acc_42",
            },
        )

    def test_anthropic_without_a_cache_sends_zeros(self) -> None:
        message = recorded(ANTHROPIC_ANSWER)
        message.usage.cache_read_input_tokens = None
        message.usage.cache_creation_input_tokens = None

        item = self.sent(send_anthropic_usage, message)

        self.assertEqual((item["inputTokens"], item["cacheReadTokens"], item["cacheWriteTokens"]), (1000, 0, 0))
