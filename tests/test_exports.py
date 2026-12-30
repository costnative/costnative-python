"""Holds the names programs are written against, one a line in ``exports.txt``: a release only adds to them.

The generated ``costnative._api`` is private and read only through a client's resources. Record the names
the package gained with ``python -m tests.test_exports --write``, and the ones it lost too with
``--accept-breaking`` behind it.
"""

from __future__ import annotations

import enum
import importlib
import inspect
import pathlib
import sys
import unittest
from collections.abc import Callable, Iterable, Iterator
from typing import Any

import attrs

from costnative import AsyncCostnative, Costnative, models
from costnative._core import AsyncResource, Resource

LOCK = pathlib.Path(__file__).parent / "exports.txt"
WRITE = "--write"
ACCEPT_BREAKING = "--accept-breaking"
WRITE_COMMAND = f"python -m tests.test_exports {WRITE}"

PACKAGE = "costnative"
PUBLIC_MODULES = (PACKAGE, "costnative.types", "costnative.webhooks", "costnative.models")


def members(value: type) -> Iterator[str]:
    """What a program reaches on a class of ours: its fields, values, methods and properties. What it
    has from Python itself is not ours to hold, and differs between Python's versions."""
    if issubclass(value, enum.Enum):
        yield from value.__members__
    elif attrs.has(value):
        yield from (field.name for field in attrs.fields(value))
    for owner in value.__mro__:
        if owner.__module__.partition(".")[0] == PACKAGE:
            # An annotation alone is a TypedDict's key or an attribute its methods set.
            yield from inspect.get_annotations(owner)
            yield from vars(owner)


def arguments(name: str, function: Callable[..., Any]) -> Iterator[str]:
    """Each argument of ``function``, which a program passes by its name."""
    yield from (f"{name}({argument})" for argument in inspect.signature(function).parameters)


def methods(name: str, owner: object) -> Iterator[str]:
    for key, method in inspect.getmembers(owner, callable):
        if not key.startswith("_"):
            yield f"{name}.{key}"
            yield from arguments(f"{name}.{key}", method)


def exported() -> list[str]:
    names: set[str] = set()
    for module_name in PUBLIC_MODULES:
        module = importlib.import_module(module_name)
        for name in module.__all__:
            value = getattr(module, name)
            names.add(f"{module_name}.{name}")
            if inspect.isfunction(value):
                names.update(arguments(f"{module_name}.{name}", value))
            elif isinstance(value, type):
                names.update(f"{module_name}.{name}.{key}" for key in members(value) if not key.startswith("_"))
    for client in (Costnative("token"), AsyncCostnative("token")):
        owner = f"{PACKAGE}.{type(client).__name__}"
        names.update(arguments(owner, type(client)))
        names.update(methods(owner, client))
        for name, resource in vars(client).items():
            if isinstance(resource, (Resource, AsyncResource)):
                names.add(f"{owner}.{name}")
                names.update(methods(f"{owner}.{name}", resource))
    return sorted(names)


def changes(locked: Iterable[str], now: Iterable[str]) -> tuple[list[str], list[str]]:
    """What ``now`` lost and gained against ``locked``."""
    return sorted(set(locked) - set(now)), sorted(set(now) - set(locked))


def recorded() -> list[str]:
    return LOCK.read_text(encoding="utf-8").splitlines()


class ExportsTests(unittest.TestCase):
    def test_the_names_are_the_recorded_ones(self) -> None:
        now = exported()
        self.assertGreater(len(now), len(models.__all__), "the scan no longer reads the names")
        gone, added = changes(recorded(), now)
        self.assertEqual([], gone, "breaks programs written against the released package: these names are gone")
        self.assertEqual([], added, f"not in {LOCK.name}: run {WRITE_COMMAND}")

    def test_the_scan_reads_every_kind_of_name(self) -> None:
        for name in (
            "costnative.Costnative.budgets.list",
            "costnative.Costnative.budgets.list(workspace_id)",
            "costnative.Costnative(base_url)",
            "costnative.AsyncCostnative.budgets.list",
            "costnative.CostnativeError",
            "costnative.models.Budget.name",
            "costnative.webhooks.WebhookEvent.type",
            "costnative.webhooks.verify_webhook(secret)",
        ):
            with self.subTest(name):
                self.assertIn(name, exported())

    def test_a_lost_and_a_new_name_are_told_apart(self) -> None:
        self.assertEqual((["b"], ["c"]), changes(["a", "b"], ["a", "c"]))


def write(accept_breaking: bool) -> int:
    now = exported()
    gone, _ = changes(recorded() if LOCK.exists() else [], now)
    if gone and not accept_breaking:
        print("\n".join(gone))
        print(f"these names are gone; to record that too, add {ACCEPT_BREAKING}", file=sys.stderr)
        return 1
    LOCK.write_text("\n".join(now) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    if WRITE not in sys.argv:
        raise SystemExit(f"usage: {WRITE_COMMAND} [{ACCEPT_BREAKING}]")
    raise SystemExit(write(ACCEPT_BREAKING in sys.argv))
