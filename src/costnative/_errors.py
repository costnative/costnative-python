"""What a call raises when it does not return."""

from __future__ import annotations

import email.utils
import json
import math
from collections.abc import Mapping
from dataclasses import dataclass
from dataclasses import field as dataclass_field
from datetime import UTC, datetime
from typing import Any, Self

import httpx

PROBLEM_MEDIA_TYPE = "application/problem+json"


def now() -> datetime:
    return datetime.now(UTC)


@dataclass(frozen=True, slots=True)
class FieldError:
    """One entry of an error's ``field_errors``."""

    field: str | None
    """The field, parameter or header of the request that was refused, such as ``items[1].model``.
    ``None`` when it is no single one."""
    reason: str
    """Why, for a person to read."""
    code: str = ""
    """A more exact code for this refusal, such as ``gcp_access_pending``. Empty when it has none."""
    params: Mapping[str, str] = dataclass_field(default_factory=dict, hash=False)
    """The values of this refusal by name, such as ``capability`` for the capability a token lacks or
    ``max`` for the most a budget allows. The ``code`` says which there are. Empty when there are none."""


class CostnativeError(Exception):
    """A call that failed: the API answered with an error, or did not answer (``CostnativeConnectionError``).

    It is raised once the call's retries are spent.
    """

    status: int
    """The HTTP status. 0 when no answer arrived."""
    code: str
    """The machine-readable kind of error, such as ``not_found`` or ``validation_failed``. Empty when
    something in front of the API answered instead of it, as a proxy's 502 does."""
    detail: str
    """What went wrong."""
    field_errors: list[FieldError]
    """The parts of the request the API refused."""
    trace_id: str
    """Names this request to support, as ``request_id`` does."""
    request_id: str
    """The ``X-Request-Id`` to quote to support."""
    is_retryable: bool
    """Whether the same request can succeed later."""
    retry_after: float | None
    """How many seconds the API asked to wait after a 429. ``None`` for any other error."""

    def __init__(
        self,
        status: int,
        *,
        code: str = "",
        detail: str = "",
        field_errors: list[FieldError] | None = None,
        trace_id: str = "",
        request_id: str = "",
        is_retryable: bool = False,
        retry_after: float | None = None,
        title: str = "",
    ) -> None:
        self.status = status
        self.code = code
        self.detail = detail
        self.field_errors = field_errors or []
        self.trace_id = trace_id
        self.request_id = request_id
        self.is_retryable = is_retryable
        self.retry_after = retry_after
        self._title = title
        super().__init__(self._message())

    @classmethod
    def from_response(cls, response: httpx.Response) -> Self:
        """The error an answer holds. Its body has been read."""
        text = _body(response)
        known = _problem(response, text)
        entries = known.get("errors")
        return cls(
            response.status_code,
            code=_text(known, "code"),
            detail=_redirected(response) or (_text(known, "detail") if known else text.strip()),
            field_errors=[_field_error(entry) for entry in entries if isinstance(entry, dict)]
            if isinstance(entries, list)
            else [],
            trace_id=_text(known, "traceId"),
            request_id=response.headers.get("X-Request-Id", ""),
            is_retryable=known.get("isRetryable") is True or is_edge_not_found(response),
            retry_after=asked_wait(response.headers) if response.status_code == 429 else None,
            title=_text(known, "title"),
        )

    @property
    def is_not_found(self) -> bool:
        """The object does not exist or is not visible to the token. A proxy's 404 is not a missing object."""
        return self.status == 404 and self.code == "not_found"

    @property
    def is_unauthorized(self) -> bool:
        """The API does not accept the token: it is wrong, expired or revoked."""
        return self.status == 401

    @property
    def is_forbidden(self) -> bool:
        """The API knows the token and refuses it the request. ``is_missing_capability``,
        ``is_plan_upgrade_required`` and ``is_agent_writes_disabled`` say which refusal it is."""
        return self.status == 403

    @property
    def is_agent_writes_disabled(self) -> bool:
        """The write came from an AI agent, and an Owner of the organization has to let AI agents write."""
        return self.status == 403 and self.code == "agent_writes_disabled"

    @property
    def is_conflict(self) -> bool:
        """The request conflicts with the state of the object."""
        return self.status == 409

    @property
    def is_precondition_failed(self) -> bool:
        """The ``if_match`` is no longer the object's version: read it again before you retry."""
        return self.status == 412

    @property
    def is_rate_limited(self) -> bool:
        """The token is out of requests, and ``retry_after`` says for how long."""
        return self.status == 429

    @property
    def is_idempotency_key_reused(self) -> bool:
        """The ``idempotency_key`` was already used with another request."""
        return self.code == "idempotency_key_reused"

    @property
    def is_plan_upgrade_required(self) -> bool:
        """The organization's plan does not include it."""
        return self.status == 403 and self.code == "plan_upgrade_required"

    @property
    def is_missing_capability(self) -> bool:
        """The token lacks a capability, which ``missing_capability`` names."""
        return self.missing_capability is not None

    @property
    def missing_capability(self) -> str | None:
        """The capability a 403 says the token lacks. ``None`` for any other error."""
        first = self.field_errors[0] if self.field_errors else None
        if self.status != 403 or first is None or first.code != "missing_capability":
            return None
        # An API older than the params names the capability in the reason, and nothing else there.
        return first.params.get("capability") or first.reason

    def has_code(self, code: str) -> bool:
        """Whether one of ``field_errors`` carries ``code``."""
        return any(entry.code == code for entry in self.field_errors)

    def _message(self) -> str:
        # The detail, then each field error the detail does not already state. A refused command's
        # detail is only "One or more validation errors occurred", so the fields are what says what
        # to change. A single refusal's detail is its one entry's reason, so the field is put in
        # front of it; a missing capability's names its entry, which has no field, in another case.
        parts = [self.detail] if self.detail else []
        refused: list[str] = []
        for entry in self.field_errors:
            if entry.field and entry.reason and entry.reason.lower() == self.detail.lower():
                refused.append(entry.field)
            elif entry.reason and entry.reason.lower() not in self.detail.lower():
                parts.append(f"{entry.field}: {entry.reason}" if entry.field else entry.reason)
        if refused:
            parts[0] = f"{', '.join(refused)}: {self.detail}"
        text = "; ".join(parts) or self._title
        message = f"costnative: {self.status} {self.code}".rstrip() + (f": {text}" if text else "")
        if self.status == 429 and self.retry_after:
            message += f"; retry in {math.ceil(self.retry_after)}s"
        if self.request_id:
            return f"{message} (request {self.request_id})"
        return f"{message} (trace {self.trace_id})" if self.trace_id else message


class CostnativeConnectionError(CostnativeError):
    """A call that got no answer: the connection was lost or refused, or an attempt ran out of time.

    ``__cause__`` is the error of httpx. The API may still have run the call.
    """

    is_timeout: bool
    """Whether the call ran out of its ``timeout``."""

    def __init__(self, detail: str, *, is_timeout: bool) -> None:
        self.is_timeout = is_timeout
        super().__init__(0, detail=detail)

    def _message(self) -> str:
        return f"costnative: the API did not answer: {self.detail}"


def _redirected(response: httpx.Response) -> str:
    """Where a redirect points, by its scheme and host alone, since the rest of an address can hold a secret.
    Empty for an answer that is none."""
    if not 300 <= response.status_code < 400:
        return ""
    here = response.request.url
    try:
        to = here.join(response.headers.get("Location", ""))
    except httpx.InvalidURL:
        to = here
    if not to.host or (to.scheme, to.netloc) == (here.scheme, here.netloc):
        return "the server redirects, which this client does not follow"
    return f"the server redirects to {to.scheme}://{to.netloc.decode('ascii')}; set it as the base URL"


def _body(response: httpx.Response) -> str:
    """The text of an answer, empty for one whose connection broke before its end."""
    try:
        return response.text
    except httpx.ResponseNotRead:
        return ""


def _problem(response: httpx.Response, text: str) -> dict[str, Any]:
    """The API's own problem details. Another JSON body is a proxy's, whose code would pass for the API's."""
    if not _is_problem(response):
        return {}
    try:
        known = json.loads(text)
    except ValueError:
        return {}
    return known if isinstance(known, dict) else {}


def _is_problem(response: httpx.Response) -> bool:
    return response.headers.get("Content-Type", "").split(";")[0].strip().lower() == PROBLEM_MEDIA_TYPE


def _text(known: Mapping[str, Any], name: str) -> str:
    value = known.get(name)
    return value if isinstance(value, str) else ""


def _field_error(entry: Mapping[str, Any]) -> FieldError:
    params = entry.get("params")
    named = (
        {name: value for name, value in params.items() if isinstance(value, str)} if isinstance(params, dict) else {}
    )
    return FieldError(_text(entry, "field") or None, _text(entry, "reason"), _text(entry, "code"), named)


def is_edge_not_found(response: httpx.Response) -> bool:
    """A 404 without problem details is the proxy's in front of the API, answering for a backend it has
    no route to yet, and says nothing about the object."""
    return response.status_code == 404 and not _is_problem(response)


def asked_wait(headers: httpx.Headers) -> float | None:
    """Retry-After in seconds or as an HTTP date, or else the RateLimit-Reset seconds the API sends
    beside it on a 429."""
    value = headers.get("Retry-After") or headers.get("RateLimit-Reset")
    if not value:
        return None
    try:
        return max(float(int(value)), 0.0)
    except (ValueError, OverflowError):
        pass
    try:
        at = email.utils.parsedate_to_datetime(value)
    except (TypeError, ValueError):
        return None
    if at.tzinfo is None:
        at = at.replace(tzinfo=UTC)
    return max((at - now()).total_seconds(), 0.0)
