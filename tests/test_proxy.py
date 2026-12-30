"""Where the clients open their connections."""

import asyncio
import os
import socket
import unittest
from typing import NoReturn
from unittest import mock

import anyio
import httpx

from costnative import DEFAULT_BASE_URL, AsyncCostnative, Costnative, CostnativeConnectionError, _transport

from .fake_api import TOKEN, AsyncThings, FakeApi, Things, json_response, problem, thing

PROXY = "http://proxy.example:3128"
PROXY_ADDRESS = ("proxy.example", 3128)
API_ADDRESS = ("api.costnative.com", 443)
HTTP_BASE_URL = "http://localhost:8080"
HTTP_API_ADDRESS = ("localhost", 8080)
GATEWAY_BASE_URL = "https://gw.corp:8443"
GATEWAY_ADDRESS = ("gw.corp", 8443)


class EnvironmentProxyTests(unittest.TestCase):
    """Where the client opens its connection: the proxy the environment names for the base URL, or
    the API itself. Opening a socket is replaced by recording its address, so nothing leaves the test."""

    def setUp(self) -> None:
        # The proxy variables of the machine running the tests would decide every case otherwise.
        environment = {name: value for name, value in os.environ.items() if not name.lower().endswith("_proxy")}
        mock.patch.dict(os.environ, environment, clear=True).start()
        self.addCleanup(mock.patch.stopall)
        self.connections: list[tuple[str, int]] = []

        # httpcore opens every TCP connection through these two calls, from 0.16 (the floor httpx 0.23.1
        # brings) to 1.x; its backend classes moved and were renamed between those releases, so patching
        # them would hold the suite to one httpcore. httpcore turns the OSError into httpx.ConnectError, which the client raises as its own.
        def create_connection(address: tuple[str, int], *_: object, **__: object) -> NoReturn:
            self.connections.append(address)
            raise ConnectionRefusedError("the tests open no connection")

        async def connect_tcp(remote_host: str, remote_port: int, *_: object, **__: object) -> NoReturn:
            create_connection((remote_host, remote_port))

        mock.patch.object(socket, "create_connection", create_connection).start()
        mock.patch.object(anyio, "connect_tcp", connect_tcp).start()

    def first_connection(self, environment: dict[str, str], base_url: str = DEFAULT_BASE_URL) -> tuple[str, int]:
        with mock.patch.dict(os.environ, environment):
            client = Costnative(TOKEN, base_url=base_url, max_retries=0)
            with self.assertRaises(CostnativeConnectionError):
                Things(client).get("thg_1")
        return self.connections.pop()

    def first_async_connection(self, environment: dict[str, str]) -> tuple[str, int]:
        with mock.patch.dict(os.environ, environment):
            client = AsyncCostnative(TOKEN, max_retries=0)
            with self.assertRaises(CostnativeConnectionError):
                asyncio.run(AsyncThings(client).get("thg_1"))
        return self.connections.pop()

    def test_https_proxy_in_the_environment_is_used_for_the_api(self) -> None:
        self.assertEqual(self.first_connection({"HTTPS_PROXY": PROXY}), PROXY_ADDRESS)

    def test_the_async_client_uses_the_environment_proxy_too(self) -> None:
        self.assertEqual(self.first_async_connection({"HTTPS_PROXY": PROXY}), PROXY_ADDRESS)

    def test_all_proxy_alone_is_used(self) -> None:
        self.assertEqual(self.first_connection({"ALL_PROXY": PROXY}), PROXY_ADDRESS)

    def test_the_proxy_is_chosen_by_the_base_urls_scheme(self) -> None:
        self.assertEqual(self.first_connection({"HTTP_PROXY": PROXY}, HTTP_BASE_URL), PROXY_ADDRESS)
        self.assertEqual(self.first_connection({"HTTP_PROXY": PROXY}), API_ADDRESS)
        self.assertEqual(self.first_connection({"HTTPS_PROXY": PROXY}, HTTP_BASE_URL), HTTP_API_ADDRESS)

    def test_lower_case_variables_are_read_as_well(self) -> None:
        for name, base_url in (
            ("https_proxy", DEFAULT_BASE_URL),
            ("http_proxy", HTTP_BASE_URL),
            ("all_proxy", DEFAULT_BASE_URL),
        ):
            with self.subTest(name):
                self.assertEqual(self.first_connection({name: PROXY}, base_url), PROXY_ADDRESS)

    def test_a_proxy_named_without_a_scheme_is_an_http_proxy(self) -> None:
        self.assertEqual(self.first_connection({"HTTPS_PROXY": "proxy.example:3128"}), PROXY_ADDRESS)

    def test_no_proxy_covering_the_api_host_connects_directly(self) -> None:
        for name, hosts in (
            ("NO_PROXY", "api.costnative.com"),
            ("NO_PROXY", ".costnative.com"),
            ("NO_PROXY", "costnative.com"),
            ("NO_PROXY", "localhost, api.costnative.com"),
            ("NO_PROXY", "*"),
            ("no_proxy", "api.costnative.com"),
        ):
            with self.subTest(f"{name}={hosts}"):
                self.assertEqual(self.first_connection({"HTTPS_PROXY": PROXY, name: hosts}), API_ADDRESS)
        for hosts in ("gw.corp:8443", "gw.corp", ".corp:8443"):
            with self.subTest(f"NO_PROXY={hosts} for {GATEWAY_BASE_URL}"):
                self.assertEqual(
                    self.first_connection({"HTTPS_PROXY": PROXY, "NO_PROXY": hosts}, GATEWAY_BASE_URL), GATEWAY_ADDRESS
                )
        self.assertEqual(
            self.first_async_connection({"HTTPS_PROXY": PROXY, "NO_PROXY": "api.costnative.com"}), API_ADDRESS
        )

    def test_no_proxy_naming_other_hosts_keeps_the_proxy(self) -> None:
        for hosts in ("example.com", "notcostnative.com", "costnative.com.example"):
            with self.subTest(hosts):
                self.assertEqual(self.first_connection({"HTTPS_PROXY": PROXY, "NO_PROXY": hosts}), PROXY_ADDRESS)
        # An entry naming a port covers that port only.
        for hosts, base_url in (("gw.corp:9443", GATEWAY_BASE_URL), ("api.costnative.com:8443", DEFAULT_BASE_URL)):
            with self.subTest(f"NO_PROXY={hosts} for {base_url}"):
                self.assertEqual(
                    self.first_connection({"HTTPS_PROXY": PROXY, "NO_PROXY": hosts}, base_url), PROXY_ADDRESS
                )

    def test_a_failed_connection_to_the_proxy_is_retried(self) -> None:
        sleep = mock.patch.object(_transport, "_sleep").start()
        async_sleep = mock.patch.object(_transport, "_async_sleep", mock.AsyncMock()).start()
        with mock.patch.dict(os.environ, {"HTTPS_PROXY": PROXY}):
            client = Costnative(TOKEN, max_retries=1)
            with self.assertRaises(CostnativeConnectionError):
                Things(client).get("thg_1")
            self.assertEqual(self.connections, [PROXY_ADDRESS, PROXY_ADDRESS])
            self.connections.clear()
            with self.assertRaises(CostnativeConnectionError):
                asyncio.run(AsyncThings(AsyncCostnative(TOKEN, max_retries=1)).get("thg_1"))
            self.assertEqual(self.connections, [PROXY_ADDRESS, PROXY_ADDRESS])

        sleep.assert_called_once()
        async_sleep.assert_awaited_once()

    def test_an_explicit_transport_still_replaces_the_proxy(self) -> None:
        sleep = mock.patch.object(_transport, "_sleep").start()
        api = FakeApi(problem(503, "service_unavailable"), json_response(200, thing()))
        with mock.patch.dict(os.environ, {"HTTPS_PROXY": PROXY}):
            Things(api.client()).get("thg_1")

        self.assertEqual(len(api.requests), 2)
        sleep.assert_called_once()
        self.assertEqual(self.connections, [])

    def test_a_proxy_in_an_explicit_transport_wins_over_the_environment(self) -> None:
        with mock.patch.dict(os.environ, {"HTTPS_PROXY": PROXY}):
            client = Costnative(
                TOKEN, transport=httpx.HTTPTransport(proxy=httpx.Proxy("http://chosen.example:8080")), max_retries=0
            )
            with self.assertRaises(CostnativeConnectionError):
                Things(client).get("thg_1")

        self.assertEqual(self.connections, [("chosen.example", 8080)])
