import asyncio
import unittest

import httpx

from costnative import CostnativeError

from .fake_api import AsyncThings, FakeApi, Things, json_response, problem, things_page

ELSEWHERE = "https://internal.test/other/v1/things"


class PaginationTests(unittest.TestCase):
    def read(self, api: FakeApi, **options: str) -> list[str]:
        """The ids both clients read, each from its own half of the replies."""
        found = [item.id for item in Things(api.client(**options)).list()]

        async def run() -> list[str]:
            return [item.id async for item in AsyncThings(api.async_client(**options)).list()]

        self.assertEqual(found, asyncio.run(run()))
        return found

    def test_every_page_is_read_by_the_query_of_its_link_on_the_lists_own_path(self) -> None:
        pages = (things_page(["a", "b"], f"{ELSEWHERE}?page=2&limit=100&q=x%26y"), things_page(["c"]))
        api = FakeApi(*pages, *pages)
        self.assertEqual(["a", "b", "c"], self.read(api, base_url="https://gateway.test/costnative"))
        first, second = (str(request.url) for request in api.requests[:2])
        self.assertEqual("https://gateway.test/costnative/v1/things?limit=100", first)
        self.assertEqual("https://gateway.test/costnative/v1/things?page=2&limit=100&q=x%26y", second)

    def test_a_path_id_is_kept_on_every_page(self) -> None:
        api = FakeApi(things_page(["a"], f"{ELSEWHERE}?page=2"), things_page(["b"]))
        self.assertEqual(["a", "b"], [item.id for item in Things(api.client()).list_parts("thg/1")])
        self.assertEqual(
            [b"/v1/things/thg%2F1/parts", b"/v1/things/thg%2F1/parts?page=2"],
            [request.url.raw_path for request in api.requests],
        )

    def test_a_page_is_the_largest_unless_the_call_says_otherwise(self) -> None:
        api = FakeApi(things_page([]), things_page([]))
        things = Things(api.client(workspace_id="wsp_1"))
        list(things.list())
        list(things.list(limit=7))
        self.assertEqual(
            ["workspaceId=wsp_1&limit=100", "workspaceId=wsp_1&limit=7"],
            [request.url.query.decode() for request in api.requests],
        )

    def test_nothing_is_sent_before_an_item_is_asked_for_and_no_page_too_many(self) -> None:
        api = FakeApi(things_page(["a", "b"], f"{ELSEWHERE}?page=2"))
        pages = Things(api.client()).list()
        self.assertEqual([], api.requests)
        self.assertEqual("a", next(iter(pages)).id)
        self.assertEqual(1, len(api.requests))

    def test_a_list_can_be_read_again(self) -> None:
        api = FakeApi(things_page(["a"]), things_page(["b"]))
        pages = Things(api.client()).list()
        self.assertEqual([["a"], ["b"]], [[item.id for item in pages] for _ in range(2)])

    def test_whole_pages_can_be_read(self) -> None:
        replies = (things_page(["a", "b"], f"{ELSEWHERE}?page=2"), things_page(["c"]))
        api = FakeApi(*replies, *replies)
        self.assertEqual([2, 1], [len(page.data) for page in Things(api.client()).list().pages()])

        async def run() -> list[int]:
            return [len(page.data) async for page in AsyncThings(api.async_client()).list().pages()]

        self.assertEqual([2, 1], asyncio.run(run()))

    def test_the_pages_after_the_first_are_read_from_its_state_of_the_data(self) -> None:
        meta = {"dataVersion": "v7"}
        api = FakeApi(
            things_page(["a"], f"{ELSEWHERE}?page=2", meta=meta),
            things_page(["b"], f"{ELSEWHERE}?page=3&dataVersion=v7", meta=meta),
            things_page(["c"], meta=meta),
        )
        self.assertEqual(3, len(list(Things(api.client()).list())))
        self.assertEqual(
            ["limit=100", "page=2&dataVersion=v7", "page=3&dataVersion=v7"],
            [request.url.query.decode() for request in api.requests],
        )

    def test_an_empty_page_ends_the_list_even_when_it_links_on(self) -> None:
        api = FakeApi(things_page([], f"{ELSEWHERE}?page=2"))
        self.assertEqual([], list(Things(api.client()).list()))

    def test_a_link_to_the_page_itself_raises_rather_than_reading_it_for_ever(self) -> None:
        api = FakeApi(things_page(["a"], f"{ELSEWHERE}?limit=100"))
        with self.assertRaisesRegex(CostnativeError, "no end"):
            list(Things(api.client()).list())
        self.assertEqual(1, len(api.requests))

    def test_an_error_on_a_later_page_raises_after_the_items_before_it(self) -> None:
        api = FakeApi(things_page(["a"], f"{ELSEWHERE}?page=2"), problem(409, "conflict"))
        found: list[str] = []
        with self.assertRaises(CostnativeError) as raised:
            for item in Things(api.client()).list():
                found.append(item.id)
        self.assertTrue(raised.exception.is_conflict)
        self.assertEqual(["a"], found)

    def test_an_answer_that_is_no_page_raises_the_one_error(self) -> None:
        for answer in (json_response(200, {"id": "a"}), json_response(200, []), httpx.Response(200, text="<html>")):
            with self.subTest(answer.text), self.assertRaises(CostnativeError):
                list(Things(FakeApi(answer).client()).list())
