"""Against a running API: COSTNATIVE_SMOKE_BASE_URL and a COSTNATIVE_SMOKE_API_TOKEN that may create
workspaces, folders and connections, manage alerts and read costs. It works in a workspace of its own
named after the run, as every object it creates is."""

import datetime
import os
import unittest
import uuid
from decimal import Decimal

import httpx

from costnative import Costnative, CostnativeError, ResponseInfo, models
from costnative._core import Operation

BASE_URL = os.environ.get("COSTNATIVE_SMOKE_BASE_URL", "")
TOKEN = os.environ.get("COSTNATIVE_SMOKE_API_TOKEN", "")
# Three days back keeps the day inside every plan's history and apart from the TypeScript smoke's.
COST_DAY = datetime.date.today() - datetime.timedelta(days=3)
AMOUNT = "12.34567891"


@unittest.skipUnless(BASE_URL and TOKEN, "COSTNATIVE_SMOKE_BASE_URL and COSTNATIVE_SMOKE_API_TOKEN are not set")
class SmokeTests(unittest.TestCase):
    client: Costnative
    workspace: models.Workspace
    name: str

    @classmethod
    def setUpClass(cls) -> None:
        client = Costnative(TOKEN, base_url=BASE_URL)
        cls.addClassCleanup(client.close)
        cls.name = f"SDK smoke python {uuid.uuid4().hex[:8]}"
        first = next(iter(client.workspaces.list(limit=1)))
        cls.workspace = client.workspaces.create(name=cls.name, currency=first.currency)
        cls.client = client.with_options(workspace_id=cls.workspace.id)

    def test_every_page_of_a_list_is_read(self) -> None:
        ids = [workspace.id for workspace in self.client.workspaces.list(limit=1)]

        self.assertGreaterEqual(len(ids), 2, "one workspace a page, so at least two pages")
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn(self.workspace.id, ids)

    def test_a_create_sent_twice_under_one_key_creates_once(self) -> None:
        key = str(uuid.uuid4())
        info = ResponseInfo()

        first = self.client.folders.create(name=self.name, idempotency_key=key)
        second = self.client.folders.create(name=self.name, idempotency_key=key, response_info=info)

        self.assertEqual(first.id, second.id)
        self.assertEqual((201, True), (info.status, info.is_replayed))
        self.assertEqual(1, [folder.name for folder in self.client.folders.list()].count(self.name))

    def test_a_change_with_an_outdated_version_is_refused(self) -> None:
        folder = self.client.folders.create(name=f"{self.name} version")
        self.client.folders.update(folder.id, name=f"{self.name} changed", if_match=folder.etag)

        with self.assertRaises(CostnativeError) as raised:
            self.client.folders.update(folder.id, name=f"{self.name} again", if_match=folder.etag)

        self.assertTrue(raised.exception.is_precondition_failed, raised.exception)

    def test_costs_read_back_as_exact_decimal_strings(self) -> None:
        connection = self.client.connections.create(provider="custom", name=self.name, credentials={})
        # A read that names a workspace covers the connections enabled in it, and a new one is enabled in none.
        self.client.workspace_connections.create(workspace_id=self.workspace.id, connection_id=connection.id)
        entry = models.CostEntry(
            charge_period_start=COST_DAY,
            charge_category="Usage",
            service_name="sdk-smoke",
            billed_cost=AMOUNT,
            billing_currency=self.workspace.currency,
            line_item_id=self.name,
        )
        submitted = self.client.connections.submit_custom_costs(connection.id, costs=[entry])
        self.assertEqual((1, 0), (submitted.accepted_row_count, submitted.rejected_row_count))

        # Scoped to this connection, because the seeded ones carry costs of their own on COST_DAY.
        costs = self.client.costs.query(start_date=COST_DAY, end_date=COST_DAY, connection_ids=[connection.id])

        self.assertEqual(Decimal(AMOUNT), sum(Decimal(row.cost) for row in costs))

    def test_a_missing_folder_raises_not_found(self) -> None:
        with self.assertRaises(CostnativeError) as raised:
            self.client.folders.get("fld_AAAAAAAAAAAAAAAAAAAAAA")

        self.assertTrue(raised.exception.is_not_found, raised.exception)

    def test_a_path_the_api_does_not_serve_fails_once_and_is_not_missing(self) -> None:
        # The API's own 404, which is not resent as a proxy's bare 404 is, and which no client reads as
        # a missing object.
        sent: list[str] = []

        class CountingTransport(httpx.HTTPTransport):
            def handle_request(self, request: httpx.Request) -> httpx.Response:
                sent.append(request.method)
                return super().handle_request(request)

        unserved: Operation[None] = Operation("smoke.unserved", "GET", "/v1/no-such-route", {})
        with (
            Costnative(TOKEN, base_url=BASE_URL, transport=CountingTransport()) as client,
            self.assertRaises(CostnativeError) as raised,
        ):
            client._send(unserved)

        self.assertEqual(["GET"], sent, "sent once")
        self.assertEqual((404, "operation_not_found"), (raised.exception.status, raised.exception.code))
        self.assertFalse(raised.exception.is_not_found, raised.exception)
        self.assertFalse(raised.exception.is_retryable, raised.exception)

    def test_a_folder_deleted_twice_raises_not_found_the_second_time(self) -> None:
        # The answer a resent DELETE meets when its first attempt removed the object.
        created = self.client.folders.create(name=f"{self.name} delete")
        self.client.folders.delete(created.id)

        with self.assertRaises(CostnativeError) as raised:
            self.client.folders.delete(created.id)

        self.assertTrue(raised.exception.is_not_found, raised.exception)

    def test_a_refused_command_names_the_field_it_refused(self) -> None:
        # The command validator refuses a tag coverage above 100 percent under the detail "One or more
        # validation errors occurred", so only the field says what to change.
        with self.assertRaises(CostnativeError) as raised:
            self.client.cost_alerts.create(
                name=self.name, type_="tagCoverage", threshold=models.CostAlertThresholdRequest(percent=101)
            )

        self.assertIn("threshold", [entry.field for entry in raised.exception.field_errors], raised.exception)
        self.assertIn("threshold: ", str(raised.exception))
