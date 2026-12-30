"""What an argument becomes before it is sent, refused where the API could only guess at what was meant."""

from __future__ import annotations

import datetime
import decimal
import os
import re
from collections.abc import Mapping, Sequence
from pathlib import PurePath
from typing import Any, BinaryIO, TypeVar

from ._contract import AMOUNTS
from .types import File, Unset

Upload = File | os.PathLike[str] | BinaryIO | tuple[str, bytes | BinaryIO]
"""A file to upload: a path, an open file, a name with its content, or a ``File``."""

Nothing = TypeVar("Nothing", bound=Unset | None)


def sent_day(name: str, value: datetime.date | Nothing) -> str | Nothing:
    if value is None or isinstance(value, Unset):
        return value
    if isinstance(value, datetime.datetime):
        # The value is what is wrong, as with a missing time zone: every datetime is a date to isinstance.
        raise ValueError(f"{name}: give a datetime.date, such as value.date(), and no time of day")  # noqa: TRY004
    return value.isoformat()


def sent_instant(name: str, value: datetime.datetime | Nothing) -> str | Nothing:
    if value is None or isinstance(value, Unset):
        return value
    if value.utcoffset() is None:
        raise ValueError(f"{name}: give the datetime a time zone, such as datetime.now(timezone.utc)")
    return value.isoformat()


def sent_decimal(name: str, value: decimal.Decimal | str | Nothing) -> str | Nothing:
    given: Any = value
    if isinstance(given, float):
        raise TypeError(f"{name}: pass a str or a Decimal, a float is not exact")
    if isinstance(given, (decimal.Decimal, int)):
        # Not str(), which writes a Decimal of 100 as 1E+2 where it was calculated so.
        return format(decimal.Decimal(given), "f")
    return value  # type: ignore[return-value]


# What the generated models call the values of a list or of a field of several kinds, behind the field's own name.
_PLACE = re.compile(r"(_type_\d+|_item_data)+$")


def sent_object(name: str, value: Any) -> dict[str, Any]:
    """A nested object: a model as the API reads it, or a mapping, in the API's own names."""
    if isinstance(value, Mapping):
        return {member: _inside(str(member), held) for member, held in value.items() if not isinstance(held, Unset)}
    if not hasattr(value, "to_dict"):
        field = _PLACE.sub("", name)
        raise TypeError(f"{field}: pass a model of costnative.models or a dict, not a {type(value).__name__}")
    sent: dict[str, Any] = value.to_dict()
    return sent


def _inside(member: str, value: Any) -> Any:
    """What a mapping holds under ``member``, written as a model writes a value of its kind.

    A mapping does not say which of its fields hold a day, so a datetime is always sent as an instant.
    """
    if isinstance(value, Mapping) or hasattr(value, "to_dict"):
        return sent_object(member, value)
    if isinstance(value, (list, tuple)):
        return [_inside(member, held) for held in value]
    if isinstance(value, datetime.datetime):
        return sent_instant(member, value)
    if isinstance(value, datetime.date):
        return sent_day(member, value)
    if member in AMOUNTS and not isinstance(value, bool):
        return sent_decimal(member, value)
    if isinstance(value, decimal.Decimal):
        raise TypeError(f"{member}: pass an int or a float, a Decimal is for an amount")
    return value


def as_list(value: Any) -> Any:
    """The list a body's model reads, of any sequence."""
    return list(value) if isinstance(value, Sequence) and not isinstance(value, (str, bytes)) else value


def upload_files(files: Sequence[Upload]) -> list[File]:
    """The files of an upload, each under its name, whose ending says what the file is."""
    if isinstance(files, (str, bytes)):
        raise TypeError("costnative: pass the files of an upload as a list, such as [Path('costs.csv')]")
    taken = [_file(given) for given in files]
    if not taken:
        raise ValueError("costnative: an upload needs at least one file")
    for file in taken:
        if not file.name:
            raise ValueError("costnative: each file of an upload needs its name, such as costs.csv")
    return taken


def _file(given: Any) -> File:
    if isinstance(given, File):
        return _held(given)
    if isinstance(given, tuple):
        return _held(File(*given))
    if isinstance(given, os.PathLike):
        path = os.fspath(given)
        with open(path, "rb") as opened:
            return File(PurePath(path).name, opened.read())
    if not hasattr(given, "read"):
        raise TypeError(
            f"costnative: a {type(given).__name__} is no file: pass a pathlib.Path, an open file, or a name and its bytes"
        )
    # A file opened by its descriptor has a number for a name.
    name = getattr(given, "name", "")
    return _held(File(PurePath(name).name if isinstance(name, str) else "", given))


def _read(stream: Any) -> Any:
    """What is left of the stream, which stands where it stood again, so the next call given it sends the same."""
    if not getattr(stream, "seekable", bool)():
        return stream.read()
    start = stream.tell()
    content = stream.read()
    stream.seek(start)
    return content


def _held(file: File) -> File:
    """The file with its content in memory. A stream can be read once, so a retry would send an empty file."""
    content: Any = file.content if isinstance(file.content, (bytes, str)) else _read(file.content)
    if isinstance(content, str):
        raise TypeError(f"costnative: {file.name or 'a file'} holds text: open it in binary mode, or pass its bytes")
    return File(file.name, content, file.content_type)
