# costnative

Python client for the [Costnative](https://costnative.com) Public API: a typed method for every
operation, sync and async, iteration over every page, safe retries and exact decimal money.

Guide: <https://docs.costnative.com/developers/sdks>.

## Install

```bash
pip install costnative
```

It needs Python 3.11 or later and an API token, created under **Settings**, **API tokens**, in any
Costnative organization. Give the token only the capabilities your script needs.

## Quick start

```python
import os

from costnative import Costnative

client = Costnative(os.environ["COSTNATIVE_API_TOKEN"])

for workspace in client.workspaces.list():
    print(workspace.id, workspace.name)
```

## Names

A name comes from the operation's address in the [API reference](https://docs.costnative.com/api), so one you
know gives you the others. `GET /v1/costs/summary`, the operation `GetCostSummary`, is:

- Go: `client.GetCostSummary`, the operation itself
- Python, TypeScript: `client.costs.get_summary`, `client.costs.getSummary`, the address's first word, then the rest
- MCP tool: `get_cost_summary`, the operation in snake case
- Command: `costnative cost get-summary`, the Python name in the singular, with hyphens
- Terraform: `costnative_cost_summary`, the operation without its verb

`GET /v1/costs`, the cost by service, region or tag, is `QueryCosts`: `costs.query`, `query_costs`, `cost query`,
`costnative_costs`.

An iteration over a list reads every page.

## Configuration

```python
client = Costnative(
    os.environ["COSTNATIVE_API_TOKEN"],
    workspace_id="wsp_aaaa",  # the workspace of a call that names none
    timeout=60,  # seconds for each attempt, 30 by default, 0 for no limit
    max_retries=5,  # after a server error, 3 by default, 0 for none
    max_rate_limit_wait=10,  # seconds for all rate limits of a call, 60 by default
    user_agent="my-app/1.4.0",  # names your program to the API
)
```

Building an AI agent? Set `agent`, so that an Owner's setting for AI agents applies to it.

`base_url` points the client at another host. The token travels with every request, so it must use
`https://`. Plain `http://` is accepted only for `localhost`, `127.0.0.1` and `::1`, and any other
raises `ValueError`, as does a token that is empty or holds a character no token has. White space around the
token is dropped. The client follows no redirect, because the token would travel along: the call fails, and
the error names the host to set as `base_url`. `transport` takes an httpx transport of yours.

A create that gets no answer in time is sent once more under its idempotency key, so it never creates twice. Any
other call fails. `timeout=120`, passed to a call, sets the limit for that call alone.

`client.me.get().default_workspace_id` is the token's own workspace, for a script that is given none.
`client.with_options(workspace_id="wsp_cccc")` is a copy with other options, over the same connections.
Use the client in a `with` block, or call `close()`, to close them.

The token is an organization token (`cf_org_`) or a workspace token (`cf_ws_`). A workspace token works
in its own workspace only: lists return that workspace's items, naming another workspace fails with a
404, as an absent one does, and organization-level calls such as billing need an organization token.

Calls go through the proxy that `HTTPS_PROXY` or `ALL_PROXY` names (`HTTP_PROXY` for an `http://` base
URL), and straight to a host that `NO_PROXY` covers.

## Calling the API

Each resource is an attribute of the client, and each operation a method on it. The ids in its path come
first, and its query and the fields of its body are keyword arguments:

```python
folder = client.folders.create(name="Finance", parent_folder_id="fld_aaaa")
print(client.folders.get(folder.id).name)
```

A name Python keeps for itself has an underscore at its end: `filter_`, `type_`. An object inside a body
is a model from `costnative.models`.

A `workspace_id` left out is the client's own. A call that needs a workspace and has neither raises `ValueError`
before it is sent. `costs.query`, `costs.get_summary`, `budgets.list`, `anomalies.list` and `events.list` need none and
read every workspace the token reaches.

### Change part of an object

An update sends only the arguments you pass. `None` empties a field, and one left out keeps its value:

```python
client.folders.update("fld_bbbb", name="Finance and tax", saved_filter_id=None)
```

### Change an object only if nobody else did

An object you read, create or update carries its version in `etag`. Pass it to a write, and the write
applies only while the object is unchanged:

```python
from costnative import CostnativeError

folder = client.folders.get("fld_bbbb")
try:
    client.folders.delete(folder.id, if_match=folder.etag)
except CostnativeError as error:
    if not error.is_precondition_failed:
        raise
    print("someone changed it since: read it again before you retry")
```

An object read from a list carries no version. Passing its `etag` raises `ValueError`, and a write
without `if_match` applies whatever the version.

### Async

`AsyncCostnative` has the same resources, methods and options. A call is awaited, and a list is read with
`async for`:

```python
import asyncio

from costnative import AsyncCostnative


async def main() -> None:
    async with AsyncCostnative(os.environ["COSTNATIVE_API_TOKEN"], workspace_id="wsp_aaaa") as costnative:
        async for folder in costnative.folders.list():
            print(folder.name)


asyncio.run(main())
```

## Pagination

A list method yields the items of every page, one by one, until there are no more or your loop stops.
Nothing is sent before the first item is asked for. `pages()` yields whole pages instead, with what a
page says beside its items:

```python
import datetime

costs = client.costs.query(start_date=datetime.date(2026, 9, 1), end_date=datetime.date(2026, 9, 30))
for page in costs.pages():
    print(page.meta.data_version, len(page.data))
```

It asks for the largest pages the API serves unless `limit` says otherwise. Each page is requested from
the client's own base URL, so the token goes nowhere else. Cost data is read from one state: when a sync
changes it between two pages, the next page fails with `is_conflict`, and you read the list again.

## Money

An amount is a string holding the exact decimal the API computed, such as `"1234.56789012"`, never a
float. Convert it with `decimal.Decimal(amount)` to calculate with it. An amount you send is a `Decimal` or a
string, and a `float` raises `TypeError`, because it is not exact.

A day is a `datetime.date`. An instant is a `datetime.datetime` with its time zone, such as
`datetime.datetime.now(datetime.timezone.utc)`, and one without raises `ValueError`.

## Nested values

A map, such as the `dimensions` of a cost row or the `credentials` of a connection, is a plain `dict`. A nested object you
send is its class in `costnative.models` or a `dict` with the API's own field names:

```python
grants = [{"principal": {"type": "team", "id": "team_aaaa"}, "accessLevel": "canView"}]
client.folders.set_access(
    "fld_bbbb",
    is_restricted=True,
    grants=grants,
)
```

## Upload cost files

```python
from pathlib import Path

upload = client.connections.upload_custom_costs("prv_aaaa", files=[Path("costs-2026-10.csv")])
```

A file is a path, an open file, a name with its bytes such as `("costs.csv", data)`, or a `File`. The API reads
its name and checks the ending, `.csv` or `.csv.gz` for cost files.

## Errors

A call that fails raises `CostnativeError`: its `status`, the machine-readable `code`, the `detail`, the
parts of the request the API refused in `field_errors`, and the `trace_id` and `request_id` to quote to
support.

```python
try:
    client.folders.get("fld_bbbb")
except CostnativeError as error:
    if error.is_not_found:
        print("the token sees no such folder")
    elif error.is_retryable:
        print("the same request can succeed later")
    else:
        raise
```

Its message is one line with the `status`, the `code`, what went wrong and the `request_id` to quote to
support: `costnative: 404 not_found: No such folder. (request req_42)`.

- `is_not_found`: the object does not exist or is not visible to the token. A proxy's 404 is not a missing
  object, and an ID of another form than the object's is a 400.
- `is_unauthorized`: the API does not accept the token, which is wrong, expired or revoked.
- `is_forbidden`: any 403. The last three below say which.
- `is_conflict`: the request conflicts with the state of the object.
- `is_precondition_failed`: an `if_match` that is no longer current.
- `is_idempotency_key_reused`: an `idempotency_key` already used with another request.
- `is_rate_limited`: the token is out of requests, and `retry_after` says for how many seconds.
- `is_plan_upgrade_required`: the organization's plan does not include it.
- `is_missing_capability`: the token lacks a capability, which `missing_capability` names.
- `is_agent_writes_disabled`: the organization does not let AI agents create and change objects.
- `has_code(code)`: one of the `field_errors` carries `code`.

A call that got no answer raises `CostnativeConnectionError`, a `CostnativeError` whose `status` is 0. Its
`is_timeout` says whether the attempt ran out of time. The API may still have run the call.

## Retries

A 429 is retried for every method, because the API's rate limiter refuses a request before it runs. The
wait honours `Retry-After`. The waits of one call stay within 60 seconds in all, or what
`max_rate_limit_wait` sets, and a longer one raises the error at once.

A server error or a lost connection is retried up to three times for a read, an update, a deletion and
every create, but not for an action such as a sync, which could run twice. After a server error a write
with `if_match` is not sent again either, because the first attempt may have changed the version. A
proxy's 404 while the API restarts is retried like a server error. A create that
gets no answer in time is sent once more, and no other request that times out is.

A deletion can be answered as not found when its first attempt removed the object and only the answer was
lost. After a deletion, `is_not_found` means the object is gone, or that the id is wrong or out of the
token's reach. Treat it as done only when the id came from this token's own read.

Every create sends its own `Idempotency-Key` and repeats it on each retry, so the API answers a retried
create with its first response instead of creating twice. Pass `idempotency_key` to choose the key, for
example so that a job run again gets what its first run created. A replayed answer leaves out what the API
shows only once, such as a webhook's generated signing secret. `response_info` tells the two apart:

```python
from costnative import ResponseInfo

info = ResponseInfo()
folder = client.folders.create(name="Finance", idempotency_key="finance-folder-setup", response_info=info)
if info.is_replayed:
    print("an earlier attempt created", folder.id)
```

## Verify a webhook

`costnative.webhooks.verify_webhook` checks that a delivery to a webhook channel came from Costnative and
returns its body. Pass the body exactly as received, before any JSON parsing, the request's headers and the channel's signing
secret as Costnative showed it: `whsec_` followed by base64. It checks every signature in
`webhook-signature`, so a delivery signed during a secret rotation verifies with either secret, and
refuses a `webhook-timestamp` more than five minutes from now. A refused delivery raises
`WebhookVerificationError`, whose `code` says why.

```python
from costnative.webhooks import WebhookVerificationError, verify_webhook


def receive(body: bytes, headers: dict[str, str], secret: str) -> int:
    try:
        event = verify_webhook(body, headers, secret)
    except WebhookVerificationError as error:
        if error.code == "invalid_secret":
            raise
        return 401
    print(event["type"], event["subject"])
    return 200
```

The code `invalid_secret` means that the secret you passed is not a webhook secret. Copy it again from
the channel, where it starts with `whsec_`.

## Versions

Versions are `v0.1.N`, and each release raises the last number. Where a release asks you to change something,
that line of its [release notes](https://github.com/costnative/costnative-python/releases) starts with `Breaking:`.

The Costnative Go, Python and TypeScript clients share one version number, and any release may add what a
newer API contract adds. `costnative.CONTRACT_SHA256` names that contract: it is the SHA-256 of
the API document a release was generated from.

What this page and the methods' own documentation name is the client's interface. A module whose name
starts with an underscore is not, and can change in any release.

## Development

`costnative/_api`, `costnative/models`, `types.py` and `_contract.py` are generated from the Public API's
contract, so a change to them arrives from the generator with the next release. The rest is written by
hand.

```bash
python3 -m venv .venv
.venv/bin/pip install --require-hashes -r requirements-dev.txt
PYTHONPATH=src .venv/bin/python -m unittest discover -s tests -t .
.venv/bin/ruff check . && .venv/bin/ruff format --check .
.venv/bin/basedpyright
```

## Support

Questions, bugs, ideas and vulnerabilities all go to <https://costnative.com/contact>. Name the version you
use and the message you saw, and leave out tokens. [SECURITY.md](https://github.com/costnative/costnative-python/blob/main/SECURITY.md)
says what else a vulnerability report needs.

## Documentation for AI agents

The documentation is Markdown too. The guide to this package is
<https://docs.costnative.com/developers/sdks.md>, and <https://docs.costnative.com/llms.txt> is where an
agent starts. Every guide is Markdown at its address with `.md` at the end, and
<https://docs.costnative.com/llms-full.txt> holds them all in one file to search.
The API's contract is <https://docs.costnative.com/openapi/public.v1.json>.

## License

Apache-2.0, see `LICENSE`.
