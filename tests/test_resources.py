"""Every generated method, found by looking and never named here: it sends what its operation says."""

from __future__ import annotations

import asyncio
import collections.abc
import datetime
import decimal
import enum
import inspect
import io
import json
import pydoc
import re
import sys
import tempfile
import types
import typing
import unittest
from collections.abc import Iterator
from pathlib import Path
from typing import Any
from unittest import mock

import attrs
import httpx

from costnative import UNSET, AsyncCostnative, Costnative, CostnativeError, File, Unset, models
from costnative._core import AsyncPages, AsyncResource, Operation, Pages, Resource

from .fake_api import FakeApi, json_response

REFUSED = json_response(400, {"code": "validation_failed"})


def resources(client: Costnative | AsyncCostnative) -> dict[str, Any]:
    return {name: value for name, value in vars(client).items() if isinstance(value, (Resource, AsyncResource))}


def methods(resource: Any) -> dict[str, Any]:
    found = inspect.getmembers(resource, inspect.ismethod)
    return {name: method for name, method in found if not name.startswith("_")}


def value_of(hint: Any) -> Any:
    """Some value of a type: the first member of a union that is one, and an object with what it requires."""
    origin, arguments = typing.get_origin(hint), typing.get_args(hint)
    if origin in (typing.Union, types.UnionType):
        return value_of(next(member for member in arguments if member not in (Unset, types.NoneType)))
    if origin is typing.Literal:
        return arguments[0]
    if origin in (list, collections.abc.Sequence):
        return [value_of(arguments[0])]
    if origin is dict:
        return {"key": value_of(arguments[1])}
    if hint is Any or hint is object:
        return "value"
    if hint is File:
        return File("a.csv", io.BytesIO(b"a"), "text/csv")
    simple: dict[Any, Any] = {
        str: "value",
        int: 1,
        float: 1.5,
        bool: True,
        decimal.Decimal: decimal.Decimal("1.50"),
        datetime.date: datetime.date(2026, 9, 1),
        datetime.datetime: datetime.datetime(2026, 9, 1, tzinfo=datetime.UTC),
    }
    if hint in simple:
        return simple[hint]
    if isinstance(hint, type) and issubclass(hint, enum.Enum):
        return next(iter(hint))
    if attrs.has(hint):
        hints = hints_of(hint)
        needed = [field for field in attrs.fields(hint) if field.init and field.default is attrs.NOTHING]
        return hint(**{field.name: value_of(hints[field.name]) for field in needed})
    raise AssertionError(f"no value for {hint}")


def snake(name: str) -> str:
    return re.sub(r"([A-Z])", r"_\1", name).lower()


def in_path(value: Any) -> str:
    return str(value.value if isinstance(value, enum.Enum) else value)


def hints_of(target: Any) -> dict[str, Any]:
    # A model imports the models it refers to only for the type checker.
    module = vars(sys.modules[target.__module__])
    return typing.get_type_hints(target, globalns={**vars(models), **module})


def calls(client: Costnative | AsyncCostnative) -> Iterator[tuple[str, Any, Operation[Any], dict[str, Any]]]:
    """Every method with its operation and every argument it can take."""
    for resource, held in resources(client).items():
        operations = {
            operation.name: operation
            for operation in vars(sys.modules[type(held).__module__]).values()
            if isinstance(operation, Operation)
        }
        for name, method in methods(held).items():
            hints = hints_of(method.__func__)
            taken = [key for key in inspect.signature(method).parameters if key != "response_info"]
            arguments = {key: value_of(hints[key]) for key in taken}
            yield f"{resource}.{name}", method, operations[f"{resource}.{name}"], arguments


class ResourceTests(unittest.TestCase):
    def check(self, request: httpx.Request, operation: Operation[Any], arguments: dict[str, Any]) -> None:
        path = re.sub(r"\{(\w+)\}", lambda named: in_path(arguments[snake(named[1])]), operation.path)
        self.assertEqual((operation.method, path), (request.method, request.url.path))
        self.assertEqual("idempotency_key" in arguments, operation.idempotent)
        self.assertEqual("value" if operation.idempotent else None, request.headers.get("Idempotency-Key"))
        self.assertEqual("value" if "if_match" in arguments else None, request.headers.get("If-Match"))

    def test_every_method_sends_its_operation_with_every_argument(self) -> None:
        client = Costnative("key")
        count = 0
        for name, method, operation, arguments in calls(client):
            with self.subTest(name):
                api = FakeApi(REFUSED)
                method.__self__._client = api.client()
                with self.assertRaises(CostnativeError) as raised:
                    answer = method(**arguments)
                    if isinstance(answer, Pages):
                        list(answer)
                self.assertEqual(400, raised.exception.status)
                self.check(api.requests[0], operation, arguments)
                count += 1
        self.assertGreater(count, 200)

    def test_every_async_method_sends_the_same(self) -> None:
        async def run(method: Any, arguments: dict[str, Any]) -> None:
            answer = method(**arguments)
            if isinstance(answer, AsyncPages):
                async for _ in answer:
                    pass
            else:
                await answer

        client = AsyncCostnative("key")
        for name, method, operation, arguments in calls(client):
            with self.subTest(name):
                api = FakeApi(REFUSED)
                method.__self__._client = api.async_client()
                with self.assertRaises(CostnativeError):
                    asyncio.run(run(method, arguments))
                self.check(api.requests[0], operation, arguments)

    def test_both_clients_have_the_same_resources_methods_and_arguments(self) -> None:
        sync, asynchronous = resources(Costnative("key")), resources(AsyncCostnative("key"))
        self.assertEqual(list(sync), list(asynchronous))
        for name, resource in sync.items():
            with self.subTest(name):
                self.assertEqual(
                    {key: list(inspect.signature(method).parameters) for key, method in methods(resource).items()},
                    {
                        key: list(inspect.signature(method).parameters)
                        for key, method in methods(asynchronous[name]).items()
                    },
                )

    def test_every_method_is_documented(self) -> None:
        for name, method, operation, _ in calls(Costnative("key")):
            with self.subTest(name):
                self.assertIn(f"{operation.method} {operation.path}", inspect.getdoc(method) or "")


class ExampleTests(unittest.TestCase):
    """Two operations by name, for what only a real body shows: a field left out, and one emptied."""

    def test_a_create_sends_only_what_it_is_given(self) -> None:
        api = FakeApi(REFUSED)
        with self.assertRaises(CostnativeError):
            api.client(workspace_id="wsp_1").folders.create(name="Finance")
        self.assertEqual(b'{"workspaceId":"wsp_1","name":"Finance"}', api.requests[0].content.replace(b" ", b""))

    def test_none_empties_a_field_and_one_left_out_is_not_sent(self) -> None:
        api = FakeApi(REFUSED)
        with self.assertRaises(CostnativeError):
            api.client().folders.update("fld_1", saved_filter_id=None)
        self.assertEqual(b'{"savedFilterId":null}', api.requests[0].content.replace(b" ", b""))


class ValueTests(unittest.TestCase):
    """What an argument becomes on the wire, and what is refused because the API could only guess at it."""

    def setUp(self) -> None:
        self.api = FakeApi(*[REFUSED] * 4)
        self.client = self.api.client(workspace_id="wsp_1", max_retries=0)

    def body(self, method: Any, **arguments: Any) -> dict[str, Any]:
        with self.assertRaises(CostnativeError):
            method(**arguments)
        return json.loads(self.api.requests[-1].content)

    def test_money_is_sent_exactly_from_a_decimal_or_a_text(self) -> None:
        create = self.client.budgets.create
        for amount, wanted in (
            (decimal.Decimal("1E+2"), "100"),
            (decimal.Decimal("100.50"), "100.50"),
            ("7.10", "7.10"),
        ):
            with self.subTest(amount):
                self.assertEqual(wanted, self.body(create, name="b", amount=amount)["amount"])

    def test_a_float_is_no_money_wherever_it_stands(self) -> None:
        day = datetime.date(2026, 9, 1)
        for send in (
            lambda: self.client.budgets.create(name="b", amount=100.5),
            lambda: self.client.budgets.create(name="b", periods=[models.BudgetPeriodRequest(day, amount=100.5)]),
        ):
            with self.assertRaisesRegex(TypeError, r"^amount: pass a str or a Decimal, a float is not exact$"):
                send()
        self.assertEqual([], self.api.requests)

    def test_an_instant_needs_its_time_zone(self) -> None:
        create = self.client.notes.create
        with self.assertRaisesRegex(ValueError, r"^occurred_at: give the datetime a time zone, such as datetime\.now"):
            create(text="t", cost_report_ids=["rep_1"], occurred_at=datetime.datetime(2026, 12, 1, 9))
        self.assertEqual([], self.api.requests)
        berlin = datetime.timezone(datetime.timedelta(hours=1))
        body = self.body(
            create, text="t", cost_report_ids=["rep_1"], occurred_at=datetime.datetime(2026, 12, 1, 9, tzinfo=berlin)
        )
        self.assertEqual("2026-12-01T09:00:00+01:00", body["occurredAt"])

    def test_a_day_is_no_instant_in_a_body_or_a_query(self) -> None:
        noon = datetime.datetime(2026, 12, 1, 12, tzinfo=datetime.UTC)
        with self.assertRaisesRegex(ValueError, r"^start_date: give a datetime\.date"):
            self.client.notes.create(text="t", cost_report_ids=["rep_1"], start_date=noon)
        with self.assertRaisesRegex(ValueError, r"^start_date: give a datetime\.date"):
            self.client.notes.list(start_date=noon)
        self.assertEqual([], self.api.requests)
        day = datetime.date(2026, 12, 1)
        body = self.body(self.client.notes.create, text="t", cost_report_ids=["rep_1"], start_date=day)
        self.assertEqual("2026-12-01", body["startDate"])


class Unseekable:
    """A stream that can be read once, as the body of a response or a pipe is."""

    name = "costs.csv"

    def __init__(self, content: bytes) -> None:
        self._content = io.BytesIO(content)

    def read(self, size: int = -1) -> bytes:
        return self._content.read(size)


class Socket(httpx.BaseTransport):
    """Reads each request's body from its stream, as a connection does. A mock transport keeps the first
    reading and shows it again."""

    def __init__(self, *replies: httpx.Response) -> None:
        self._replies = list(replies)
        self.bodies: list[bytes] = []

    def handle_request(self, request: httpx.Request) -> httpx.Response:
        assert isinstance(request.stream, httpx.SyncByteStream)
        self.bodies.append(b"".join(request.stream))
        reply = self._replies.pop(0)
        return httpx.Response(reply.status_code, headers=reply.headers, content=reply.content)


class UploadTests(unittest.TestCase):
    def upload(self, *files: Any) -> str:
        api = FakeApi(REFUSED)
        with self.assertRaises(CostnativeError):
            api.client(max_retries=0).connections.upload_custom_costs("prv_1", files=files)
        return api.requests[0].content.decode()

    def test_a_file_is_taken_as_programs_hold_it(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "costs.csv"
            path.write_bytes(b"date,cost")
            with path.open("rb") as opened:
                for given in (path, opened, ("costs.csv", b"date,cost"), File("costs.csv", io.BytesIO(b"date,cost"))):
                    with self.subTest(type(given).__name__):
                        body = self.upload(given)
                        self.assertIn('name="file"; filename="costs.csv"', body)
                        self.assertIn("date,cost", body)

    def test_an_upload_sent_again_holds_the_same_file(self) -> None:
        for given in (Unseekable(b"date,cost"), ("costs.csv", Unseekable(b"date,cost"))):
            with self.subTest(type(given).__name__):
                api = Socket(httpx.Response(429, headers={"Retry-After": "0"}), REFUSED)
                client = Costnative("cf_org_test", transport=api)
                with mock.patch("costnative._transport._sleep"), self.assertRaises(CostnativeError):
                    client.connections.upload_custom_costs("prv_1", files=[given])
                self.assertEqual(2, len(api.bodies))
                for body in api.bodies:
                    self.assertIn(b"date,cost", body)

    def test_an_open_file_is_sent_whole_by_each_call_that_is_given_it(self) -> None:
        content = io.BytesIO(b"a comment\ndate,cost")
        content.readline()
        for call in ("first", "second"):
            with self.subTest(call):
                body = self.upload(("costs.csv", content))
                self.assertIn("date,cost", body)
                self.assertNotIn("a comment", body)

    def test_a_stream_that_cannot_go_back_is_a_file(self) -> None:
        class Pipe(io.BytesIO):
            def seekable(self) -> bool:
                return False

            def seek(self, *_: int) -> int:
                raise io.UnsupportedOperation("seek")

        self.assertIn("date,cost", self.upload(("costs.csv", Pipe(b"date,cost"))))

    def test_an_open_file_is_sent_from_where_it_was_read_to(self) -> None:
        content = io.BytesIO(b"a comment\ndate,cost")
        content.readline()
        body = self.upload(("costs.csv", content))
        self.assertIn("date,cost", body)
        self.assertNotIn("a comment", body)

    def test_text_is_no_file(self) -> None:
        for given in (("costs.csv", "date,cost"), File("costs.csv", io.StringIO("date,cost"))):  # type: ignore[arg-type]
            with self.assertRaisesRegex(TypeError, "^costnative: costs.csv holds text: open it in binary mode"):
                FakeApi().client().connections.upload_custom_costs("prv_1", files=[given])

    def test_an_upload_that_cannot_arrive_is_refused_before_it_is_sent(self) -> None:
        api = FakeApi()
        upload = api.client().connections.upload_custom_costs
        for files in ([], [("costs.csv", b"a"), ("", b"b")], [io.BytesIO(b"a")]):
            with self.assertRaisesRegex(ValueError, "^costnative: "):
                upload("prv_1", files=files)
        for files in ("costs.csv", ["costs.csv"]):
            with self.assertRaisesRegex(TypeError, "^costnative: "):
                upload("prv_1", files=files)
        self.assertEqual([], api.requests)


class MappingTests(unittest.TestCase):
    """A caller who has a dict passes it, and what the API answers as a map is one."""

    def test_a_map_of_an_answer_is_a_dict(self) -> None:
        row = models.CostDataPoint.from_dict(
            {"date": "2026-09-01", "hour": None, "cost": "1", "listCost": "1", "effectiveCost": "1"}
            | {"currency": "EUR", "quantity": None, "unit": None, "dimensions": {"serviceName": "Amazon EC2"}}
        )
        self.assertEqual('{"serviceName": "Amazon EC2"}', json.dumps(row.dimensions))
        self.assertEqual("Amazon EC2", row.dimensions.get("serviceName"))

    def test_a_map_is_sent_as_it_is_given(self) -> None:
        api = FakeApi(REFUSED)
        with self.assertRaises(CostnativeError):
            api.client().connections.create(provider="aws", credentials={"role_arn": "arn:aws:iam::1:role/x"})
        self.assertEqual({"role_arn": "arn:aws:iam::1:role/x"}, json.loads(api.requests[0].content)["credentials"])

    def test_a_nested_object_is_a_model_or_a_dict(self) -> None:
        grant = {"principal": {"type": "user", "id": "usr_1"}, "accessLevel": "canView"}
        for given in (grant, models.ObjectGrantEntry.from_dict(grant)):
            for grants in ([given], (given,)):
                with self.subTest(type(given).__name__, held_in=type(grants).__name__):
                    api = FakeApi(REFUSED)
                    with self.assertRaises(CostnativeError):
                        api.client().folders.set_access("fld_1", is_restricted=True, grants=grants)
                    self.assertEqual([grant], json.loads(api.requests[0].content)["grants"])

    def test_a_field_that_may_be_null_takes_every_mapping_too(self) -> None:
        api = FakeApi(REFUSED)
        with self.assertRaises(CostnativeError):
            api.client().cost_reports.create(
                name="Cloud", workspace_id="wsp_1", settings=types.MappingProxyType({"showCredits": True})
            )
        self.assertEqual({"showCredits": True}, json.loads(api.requests[0].content)["settings"])

    def test_a_value_inside_a_dict_is_written_as_a_models_is(self) -> None:
        def sent(period: Any) -> Any:
            api = FakeApi(REFUSED)
            with self.assertRaises(CostnativeError):
                api.client().budgets.create(name="b", workspace_id="wsp_1", periods=[period])
            return json.loads(api.requests[0].content)["periods"]

        day, held = datetime.date(2026, 1, 1), [{"startDate": "2026-01-01", "amount": "100.10"}]
        for amount in ("100.10", decimal.Decimal("100.10")):
            self.assertEqual(held, sent({"startDate": day, "amount": amount}))
        self.assertEqual([{"amount": "100"}], sent({"amount": 100, "startDate": UNSET}))
        with self.assertRaisesRegex(TypeError, "^amount: pass a str or a Decimal, a float is not exact"):
            sent({"startDate": day, "amount": 100.1})

    def test_a_dict_may_hold_a_model_and_a_number_that_is_no_amount(self) -> None:
        api = FakeApi(REFUSED)
        principal = models.ObjectGrantEntry.from_dict(
            {"principal": {"type": "user", "id": "usr_1"}, "accessLevel": "canView"}
        ).principal
        with self.assertRaises(CostnativeError):
            api.client().folders.set_access(
                "fld_1",
                is_restricted=True,
                grants=[{"principal": principal, "accessLevel": "canView", "percent": 12.5}],
            )
        self.assertEqual(
            [{"principal": {"type": "user", "id": "usr_1"}, "accessLevel": "canView", "percent": 12.5}],
            json.loads(api.requests[0].content)["grants"],
        )

    def test_a_decimal_inside_a_dict_is_an_amount_alone(self) -> None:
        with self.assertRaisesRegex(TypeError, "^percent: pass an int or a float"):
            FakeApi().client().folders.set_access(
                "fld_1", is_restricted=True, grants=[{"percent": decimal.Decimal("12.5")}]
            )

    def test_an_instant_inside_a_dict_needs_its_time_zone(self) -> None:
        with self.assertRaisesRegex(ValueError, "^at: give the datetime a time zone"):
            FakeApi().client().folders.set_access(
                "fld_1", is_restricted=True, grants=[{"at": datetime.datetime(2026, 1, 1)}]
            )

    def test_what_is_neither_is_refused_by_name(self) -> None:
        with self.assertRaisesRegex(TypeError, "^grants: pass a model of costnative.models or a dict, not a str"):
            FakeApi().client().folders.set_access("fld_1", is_restricted=True, grants=["usr_1"])


class HelpTests(unittest.TestCase):
    def test_a_default_says_what_it_is(self) -> None:
        text = pydoc.render_doc(Costnative(api_token="key").folders.update, renderer=pydoc.plaintext)
        self.assertRegex(text, r"\bname: [^,]*\bUnset'? = UNSET,")
